"""Build every photo, video still and background video for the ZeroMiles site.

Records exactly where each file comes from, so assets/CREDITS.md can be
regenerated and audited. Requires ffmpeg and Pillow + numpy.

Usage:
    python3 make_media.py --mixkit DIR --photos DIR --out ASSETS_DIR

--mixkit  folder holding Mixkit source clips named <id>.mp4 (720p). Missing
          clips are downloaded from assets.mixkit.co.
--photos  folder holding the original CC0 photos (PNG/JPG/WebP) named as in PHOTOS.
--out     the site's assets folder; writes img/ and video/ inside it.

Licences: every Mixkit clip below was checked on its Mixkit page and is under the
Mixkit *Stock Video Free License* (commercial use, no attribution). Restricted
clips are personal-use only and must never be added. Photos are CC0 1.0.
"""
import argparse
import json
import os
import subprocess
import urllib.request

import numpy as np
from PIL import Image

# ---------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------
MIXKIT = {  # id: Mixkit page slug (licence: Stock Video Free License, verified 2026-11-03)
    "42644": "business-meeting-in-a-meeting-room-42644",
    "42648": "business-man-exposing-graphs-42648",
    "42666": "presentation-during-a-work-team-meeting-42666",
    "4844": "young-female-employee-having-a-video-call-with-a-client-4844",
    "918": "busy-office-space-918",
    "41375": "tour-high-above-a-city-at-dusk-41375",
    "4833": "female-doctor-talking-on-a-video-call-4833",
    "4547": "people-having-a-work-meeting-around-a-table-4547",
    "4813": "business-partners-meeting-4813",
    "4807": "woman-working-on-a-computer-in-a-boardroom-4807",
    "308": "man-working-on-his-laptop-308",
    "4809": "business-people-at-work-meeting-4809",
    "4610": "woman-and-man-working-at-a-call-center-4610",
    "1512": "professional-video-camera-on-a-tripod-recording-a-talk-1512",
    "10446": "having-a-video-call-working-from-home-10446",
    # v4: meeting spaces
    "4817": "two-people-at-a-business-meeting-4817",
    "261": "office-meeting-261",
    "42643": "presentation-in-a-business-meeting-room-42643",
    "1785": "a-woman-working-in-a-boardroom-1785",
    "1817": "man-introducing-a-new-business-project-1817",
    "100306": "audience-clapping-in-a-theater-100306",
}

# Background videos: name: [(clip id, start s, duration s), ...]
VIDEOS = {
    # v4 hero: a reel through the six meeting spaces, smallest to largest (4 s each,
    # 0.6 s crossfades; must match REEL_SEG and REEL_FADE in data.py)
    "hero": [("4817", 2.0, 4.0), ("261", 2.0, 4.0), ("42643", 1.0, 4.0),
             ("1785", 4.0, 4.0), ("1817", 2.0, 4.0), ("100306", 1.0, 4.0)],
    "band-city": [("41375", 0.0, 12.0)],
    "clip-video-call": [("4844", 0.0, 10.0)],
    "clip-remote-call": [("10446", 0.0, 10.0)],
    "clip-contact-centre": [("4610", 0.0, 10.0)],
    "clip-meeting-room": [("42666", 0.0, 8.5)],
    "clip-healthcare-call": [("4833", 1.0, 10.0)],
    "clip-events": [("1512", 3.0, 10.0)],
    # v4: one clip per meeting space
    "space-small-meeting-space": [("4817", 1.5, 10.0)],
    "space-huddle-room": [("261", 0.5, 10.0)],
    "space-medium-meeting-room": [("42643", 0.0, 9.0)],
    "space-boardroom": [("1785", 2.0, 10.0)],
    "space-conference-training-room": [("1817", 1.0, 10.0)],
    "space-auditorium": [("100306", 0.0, 8.2)],
}

# Stills cut from the clips: name: (clip id, time s)
STILLS = {
    "still-display-wall": ("42644", 3.0), "still-presenter": ("42648", 2.0),
    "still-team-table": ("4547", 10.0), "still-client-meeting": ("4813", 6.0),
    "still-whiteboard-call": ("4807", 5.0), "still-laptop": ("308", 6.0),
    "still-overhead-table": ("4809", 12.0), "still-contact-centre": ("4610", 9.0),
    "still-video-call": ("4844", 3.0), "still-meeting-room": ("42666", 3.0),
    "still-healthcare-call": ("4833", 4.0),
    "still-camera": ("1512", 15.0),
    "still-visualise": ("42643", 4.0),
}

# CC0 photos (Openverse); originals are expected in --photos as <name>.<ext>
PHOTOS = [
    "photo-boardroom-glass", "photo-city-light-trails", "photo-classroom-modern",
    "photo-classroom-projector", "photo-conference-microphone", "photo-contact-centre-agent",
    "photo-data-centre", "photo-desk-headset", "photo-meeting-room-display", "photo-meeting-room-long",
    "photo-office-tower-night", "photo-patch-cables", "photo-rack-cabling", "photo-technician-rack",
    "photo-factory-robots", "photo-lecture-hall", "photo-doctor-consultation", "photo-interactive-display",
]

# Videos: light grade here; the site also mutes all video colour in CSS (filter: saturate).
VIDEO_GRADE = "eq=saturation=0.88:contrast=1.03,colorbalance=rs=-0.02:gs=-0.01:bs=0.03"
# The hero reel carries white headline text, and its office footage is bright:
# highlights are pulled down so text stays above 4.5:1 with the CSS scrim.
HERO_TONE = "curves=all='0/0 0.5/0.42 1/0.78'"


# v4: muted, near-neutral grade so photos sit with the black-and-white design.
SATURATION = 0.45
STRONG_MUTE = {"photo-data-centre", "photo-technician-rack", "photo-rack-cabling", "photo-patch-cables",
               "photo-city-light-trails", "photo-office-tower-night"}   # very saturated sources


def grade_image(im, width=1600, saturation=SATURATION):
    im = im.convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255
    lum = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])[..., None]
    a = lum + (a - lum) * saturation
    a = a * np.array([1.0, 0.995, 0.985], np.float32)     # neutral, a touch warm
    a = np.clip((a - 0.5) * 1.06 + 0.5, 0, 1)
    return Image.fromarray((a * 255 + 0.5).astype(np.uint8))


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def ensure_clip(mixkit_dir, cid):
    path = os.path.join(mixkit_dir, f"{cid}.mp4")
    if not os.path.exists(path):
        url = f"https://assets.mixkit.co/videos/{cid}/{cid}-720.mp4"
        req = urllib.request.Request(url, headers={"User-Agent": "ZeroMilesSiteBuild/3.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def build_video(name, parts, mixkit_dir, out_dir, crf):
    dst = os.path.join(out_dir, f"{name}.mp4")
    grade = VIDEO_GRADE + ("," + HERO_TONE if name == "hero" else "")
    norm = "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,setsar=1,fps=25,format=yuv420p"
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for cid, start, dur in parts:
        cmd += ["-ss", str(start), "-t", str(dur), "-i", ensure_clip(mixkit_dir, cid)]
    if len(parts) == 1:
        fc = f"[0:v]{norm},{grade}[v]"
    else:
        chains = [f"[{i}:v]{norm}[s{i}]" for i in range(len(parts))]
        fade, prev, offset = 0.7, "s0", 0.0
        for i in range(1, len(parts)):
            offset += parts[i - 1][2] - fade
            out = "x%d" % i if i < len(parts) - 1 else "m"
            chains.append(f"[{prev}][s{i}]xfade=transition=fade:duration={fade}:offset={offset:.2f}[{out}]")
            prev = out
        chains.append(f"[m]{grade}[v]")
        fc = ";".join(chains)
    run(cmd + ["-filter_complex", fc, "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast",
               "-crf", str(crf), "-profile:v", "high", "-pix_fmt", "yuv420p", "-movflags", "+faststart", dst])
    return dst


def frame_to_webp(src, t, dst, grade=False, width=1280, q=78):
    tmp = dst + ".png"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", tmp])
    im = Image.open(tmp)
    im = grade_image(im, width) if grade else im.convert("RGB")
    im.save(dst, "WEBP", quality=q, method=6)
    os.remove(tmp)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mixkit", required=True)
    ap.add_argument("--photos", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--only", nargs="*", help="rebuild only these video/still names (skips photos)")
    a = ap.parse_args()
    keep = (lambda n: n in a.only) if a.only else (lambda n: True)
    img_dir, vid_dir = os.path.join(a.out, "img"), os.path.join(a.out, "video")
    os.makedirs(img_dir, exist_ok=True)
    os.makedirs(vid_dir, exist_ok=True)

    # 1. Videos (already graded) and their poster frames (first frame, so the swap is seamless)
    for name, parts in VIDEOS.items():
        if not keep(name):
            continue
        dst = build_video(name, parts, a.mixkit, vid_dir, 27 if name == "hero" else 28)
        frame_to_webp(dst, 0.05, os.path.join(img_dir, f"poster-{name}.webp"), grade=False, q=72)

    # 2. Stills from clips (graded like the photos)
    for name, (cid, t) in STILLS.items():
        if not keep(name):
            continue
        frame_to_webp(ensure_clip(a.mixkit, cid), t, os.path.join(img_dir, f"{name}.webp"), grade=True)

    # 3. Photos
    for name in ([] if a.only else PHOTOS):
        src = next((os.path.join(a.photos, name + ext) for ext in (".png", ".jpg", ".jpeg", ".webp")
                    if os.path.exists(os.path.join(a.photos, name + ext))), None)
        if not src:
            raise SystemExit(f"Missing original photo: {name}")
        grade_image(Image.open(src), saturation=SATURATION * (0.35 if name in STRONG_MUTE else 1)).save(os.path.join(img_dir, f"{name}.webp"), "WEBP", quality=78, method=6)

    manifest = {"mixkit": MIXKIT, "videos": VIDEOS, "stills": STILLS, "photos": PHOTOS}
    with open(os.path.join(a.out, "media-manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    print(f"{len(VIDEOS)} videos, {len(STILLS)} stills, {len(PHOTOS)} photos")


if __name__ == "__main__":
    main()
