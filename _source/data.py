"""Site content. Every claim here was confirmed by the client or comes from the
existing ZeroMiles website. Unconfirmed items use layout.todo()."""

FACTS = [("2016", "Founded, NASSCOM-incubated"), ("1000+", "Customers"),
         ("50+", "Cities and towns served"), ("8", "Service hubs")]

HUBS = ["Mumbai", "Pune", "Ahmedabad", "New Delhi", "Kolkata", "Hyderabad", "Bengaluru", "Chennai"]

CLIENTS = [
    "Stock Holding Corporation", "Pidilite", "Future Generali", "ICICI Prudential",
    "JSW Group", "Bajaj Electricals", "Mahanagar Gas", "Cipla", "HR College",
    "Sony Pictures", "Tata Motors", "Cotton Corporation of India", "Adfactors PR",
    "Luthra & Luthra", "Nelson Global India",
]

# Technology brands listed on the existing ZeroMiles site (BlueJeans removed: discontinued 2024).
TECH = ["Cisco", "Microsoft Teams", "Zoom", "Poly", "Yealink", "Avaya", "Lifesize", "Barco",
        "Samsung", "Epson", "Extron", "Kramer", "AMX", "Harman", "QSC", "Biamp", "ClearOne",
        "Dolby", "Jabra", "Sennheiser", "NEC", "AudioCodes", "Grandstream", "Konftel"]

DBM = [
    ("Design", "We start from your rooms and your people.",
     "A site survey covers rooms, network, existing equipment and how people actually meet. You get a brand-neutral design and an itemised quote that reuses what still works.",
     "photo-meeting-room-long.webp", "Long meeting room with a glass wall and city view", "/services/system-integration", "How we design systems"),
    ("Build", "Installed and tested by our own engineers.",
     "In-house engineers install, integrate and test every system, connect it to Microsoft Teams, Zoom or Webex, and train the people who will use it.",
     "photo-technician-rack.webp", "Engineer working on network cabling in an equipment rack", "/services/meeting-room-integration", "How we build rooms"),
    ("Manage", "Supported for as long as you run it.",
     "Support plans from 8×5 to 24×7×365, remote help from our Centre of Excellence in Mumbai, and field engineers in eight cities.",
     "still-contact-centre.webp", "Two support agents with headsets working at their screens", "/services/managed-services", "How we look after systems"),
]

SOLUTIONS = [
    {
        "slug": "video-collaboration", "title": "Video collaboration",
        "short": "Room and cloud video that joins Teams, Zoom and Webex calls.",
        "lead": "Meeting rooms and cloud video that work with the platforms your people already use.",
        "card_img": "still-display-wall.webp",
        "hero": {"video": ("v-sol", "clip-video-call.mp4", "poster-clip-video-call.webp")},
        "points": [
            "Cloud, on-premises or hybrid deployments",
            "Rooms that join Microsoft Teams, Zoom and Webex calls",
            "Video and content sharing at up to 4K",
            "Existing equipment reused where it still performs",
            "Buy outright, or pay monthly as a service",
            "Town halls and webinars for large audiences",
        ],
        "setups": [("Huddle room, 2 to 6 people", "All-in-one video bar, wide-angle camera, one-touch join panel"),
                   ("Conference room, 8 to 16 people", "Dual displays, ceiling or table microphones, auto-framing camera"),
                   ("Boardroom", "Multiple cameras with speaker tracking, beamforming microphones, room control"),
                   ("Personal and remote", "Cloud meeting licences, headsets and desktop video")],
        "tech": ["Cisco Webex", "Zoom", "Microsoft Teams", "Lifesize", "Poly", "Yealink", "Avaya", "ClearOne"],
        "photo": ("still-whiteboard-call.webp", "Person on a video call at a desk in front of a large screen"),
        "industries": ["banking-financial-services", "education", "healthcare"],
    },
    {
        "slug": "unified-communications", "title": "Unified communications",
        "short": "Business phone systems and UCaaS, on premises or in the cloud.",
        "lead": "Calls, meetings and messaging on one system that moves with your people, on premises, in the cloud or across both.",
        "card_img": "photo-desk-headset.webp",
        "hero": {"video": ("v-sol", "clip-remote-call.mp4", "poster-clip-remote-call.webp")},
        "points": [
            "Calls, meetings, messaging and chat on one platform",
            "Wired and wireless IP and SIP desk phones",
            "Phased migration from legacy PBX systems",
            "Modular design that scales with headcount",
            "Headsets and speakerphones matched to each role",
        ],
        "setups": [("Cloud (UCaaS)", "Per-user monthly pricing; suits distributed teams and many small sites"),
                   ("On premises", "You own the call server; suits large single sites and strict data rules"),
                   ("Hybrid", "Keep what works, add cloud where it helps; suits phased migration")],
        "tech": ["Avaya", "Cisco", "NEC", "Poly", "Grandstream", "AudioCodes", "Snom", "Jabra", "EPOS", "Konftel"],
        "photo": ("still-laptop.webp", "Person working on a laptop by an office window"),
        "industries": ["banking-financial-services", "manufacturing", "healthcare"],
    },
    {
        "slug": "contact-centres", "title": "Contact centres",
        "short": "Voice, chat, email and video in one agent workspace.",
        "lead": "One workspace for every customer channel, with agents in the office or at home.",
        "card_img": "still-contact-centre.webp",
        "hero": {"video": ("v-sol", "clip-contact-centre.mp4", "poster-clip-contact-centre.webp")},
        "points": [
            "Inbound and outbound voice, video, email and chat",
            "Cloud contact centre (CCaaS) or on premises",
            "Browser-based agent and supervisor desktops (WebRTC)",
            "Call recording, monitoring and quality review",
            "Speech analytics with support for Indian languages",
            "Migration planned around your live operations",
        ],
        "setups": [("Agents", "Browser desktop, headset, customer history on one screen"),
                   ("Supervisors", "Live queues, call monitoring, quality scoring"),
                   ("Managers", "Reports on volumes, handling time and service levels")],
        "tech": ["Avaya", "Serenova", "Ozonetel", "Mihup", "Jabra", "Sennheiser", "Poly"],
        "photo": ("photo-contact-centre-agent.webp", "Person wearing a headset working at a computer screen"),
        "industries": ["banking-financial-services", "healthcare", "manufacturing"],
    },
    {
        "slug": "collaboration-spaces", "title": "Collaboration spaces",
        "short": "Huddle rooms to auditoriums, with the least hardware that does the job.",
        "lead": "Rooms where a meeting starts with one touch, built with the least hardware that does the job.",
        "card_img": "photo-interactive-display.webp",
        "hero": {"video": ("v-sol", "clip-meeting-room.mp4", "poster-clip-meeting-room.webp")},
        "points": [
            "Huddle rooms, conference rooms and boardrooms",
            "Training rooms and classrooms",
            "Auditoriums and large halls",
            "Wireless presentation and interactive displays",
            "Video walls and projection",
            "Touch panels for room control, and sound reinforcement",
        ],
        "setups": [("Huddle and conference rooms", "Display, video bar or camera kit, wireless sharing, touch panel"),
                   ("Training rooms", "Projection or large displays, lecturer tracking camera, recording"),
                   ("Auditoriums", "Sound reinforcement, multi-camera production, streaming, video wall")],
        "tech": ["Barco", "Samsung", "Epson", "Extron", "Kramer", "AMX", "Harman", "QSC", "Biamp", "Dolby", "Da-Lite", "Draper"],
        "photo": ("still-display-wall.webp", "Team meeting in a room with a wall of displays"),
        "industries": ["education", "banking-financial-services", "manufacturing"],
    },
]

SERVICES = [
    {
        "slug": "managed-services", "title": "Managed services",
        "short": "Every room and phone line working, with one number to call.",
        "lead": "Keep video, voice, contact centre and AV systems working, with one team accountable.",
        "card_img": "photo-rack-cabling.webp", "hero": {"image": "photo-data-centre.webp"},
        "points": ["Support plans at 8×5, 8×6 or 24×7×365", "On-site engineers for larger estates",
                   "Remote support from our Centre of Excellence in Mumbai",
                   "Field engineers dispatched and tracked by GPS",
                   "Tickets logged and tracked in a web support portal", "Predictable annual cost"],
        "how": [("Onboard", "We record every device, licence and room, and agree response times."),
                ("Monitor", "Our Centre of Excellence watches systems and applies updates."),
                ("Fix", "Remote fix first; a field engineer is sent when one is needed."),
                ("Review", "Regular reports on tickets, uptime and what to replace next.")],
        "photo": ("still-laptop.webp", "Engineer working on a laptop by an office window"),
    },
    {
        "slug": "system-integration", "title": "System integration",
        "short": "Brand-neutral design and installation across all four systems.",
        "lead": "Design and installation for video, voice, contact centre and AV systems that have to work together.",
        "card_img": "photo-patch-cables.webp", "hero": {"image": "photo-patch-cables.webp"},
        "points": ["Brand-neutral design based on your current and future needs",
                   "End-to-end installation by in-house engineers",
                   "Integration with Microsoft Teams, Zoom and Webex",
                   "Engineers supported nationally by our Centre of Excellence in Mumbai",
                   "Training for your users after go-live"],
        "how": [("Assess", "Survey of rooms, network and current equipment."),
                ("Design", "Brand-neutral design and itemised quote."),
                ("Deploy", "Installation, integration and testing."),
                ("Hand over", "User training and documentation.")],
        "photo": ("photo-technician-rack.webp", "Engineer working on network cabling in an equipment rack"),
    },
    {
        "slug": "meeting-room-integration", "title": "Meeting room integration",
        "short": "The audio-visual build that makes a room easy to use.",
        "lead": "Audio, video, display and control systems that make a room easy to walk into and use.",
        "card_img": "photo-boardroom-glass.webp", "hero": {"image": "photo-boardroom-glass.webp"},
        "points": ["Audio and video system design", "Touch panels for room, lighting and blind control",
                   "Sound reinforcement and conferencing PA", "Wireless presentation",
                   "Projectors, screens, interactive displays and whiteboards",
                   "On-premises and cloud digital signage"],
        "how": [("Survey", "Room size, acoustics, lighting and seating."),
                ("Design", "Drawings and a bill of materials."),
                ("Install", "Cabling, mounting, programming and tuning."),
                ("Test", "Every function checked with your team.")],
        "photo": ("photo-interactive-display.webp", "Presenter writing on an interactive display in a glass-walled room"),
    },
    {
        "slug": "meeting-rooms-as-a-service", "title": "Meeting rooms as a service",
        "short": "Hardware, licences and support for one monthly price per room.",
        "lead": "Room hardware, cloud licences and support for one predictable price per room, paid monthly.",
        "card_img": "photo-meeting-room-display.webp", "hero": {"image": "photo-meeting-room-display.webp"},
        "points": ["Operating-expense model instead of up-front capital cost",
                   "Hardware replaced quickly if it fails",
                   "4K video in every room size, from huddle room to boardroom",
                   "Multi-year fixed-fee plans for large rollouts"],
        "how": [("Choose rooms", "Pick room sizes and the platform you use."),
                ("Agree a price", "One monthly fee per room, fixed for the term."),
                ("Go live", "We install, test and train."),
                ("Stay current", "Support, updates and replacements included.")],
        "photo": ("still-team-table.webp", "Four colleagues in a meeting around a table"),
    },
    {
        "slug": "collaboration-events", "title": "Collaboration events",
        "short": "Webinars and town halls for up to 50,000 attendees.",
        "lead": "Webinars and all-hands calls that run without surprises.",
        "card_img": "still-camera.webp", "hero": {"video": ("v-srv", "clip-events.mp4", "poster-clip-events.webp")},
        "points": ["Live events for up to 50,000 attendees", "Streaming to social platforms",
                   "Rehearsal and moderator training before the day", "Q&amp;A, chat, polls and hand raising",
                   "Cloud recording and post-event reports",
                   "Attendees join from a room, laptop, phone or browser",
                   "On-site or remote technical support on the day"],
        "how": [("Plan", "Format, roles, run sheet and registration."),
                ("Rehearse", "Full mock event with presenters and moderators."),
                ("Run", "Our team manages the stream and controls."),
                ("Report", "Recording, attendance and poll results.")],
        "photo": ("photo-conference-microphone.webp", "Microphone at a conference with an audience behind"),
    },
]

INDUSTRIES = [
    {
        "slug": "banking-financial-services", "title": "Banking and insurance",
        "short": "Face-to-face conversations with clients and colleagues, without the travel.",
        "lead": "Video meetings with clients, faster decisions across branches, and contact centres for regulated businesses.",
        "card_img": "still-overhead-table.webp", "hero": {"image": "still-client-meeting.webp"},
        "points": ["Video meetings with remote customers, from branch or home",
                   "Faster decisions with teams spread across offices",
                   "Lower travel cost for meetings and training",
                   "Platforms with encryption and access controls suited to regulated businesses",
                   "Contact centres with call recording and quality review"],
        "solutions": ["video-collaboration", "contact-centres", "unified-communications"],
        "photo": ("still-team-table.webp", "Four colleagues in a meeting around a table"),
    },
    {
        "slug": "education", "title": "Education",
        "short": "Teaching that works in the room and online at the same time.",
        "lead": "Classrooms, lecture halls and auditoriums set up for live, hybrid and recorded teaching.",
        "card_img": "photo-classroom-modern.webp", "hero": {"image": "photo-lecture-hall.webp"},
        "points": ["Live and recorded classes with one-click streaming",
                   "Digital whiteboards, pen tablets and document cameras",
                   "Auto-tracking cameras that follow the lecturer",
                   "Guest lectures from anywhere, without travel cost",
                   "Meeting controls that keep uninvited guests out",
                   "Training for faculty on the new setup"],
        "solutions": ["collaboration-spaces", "video-collaboration"],
        "photo": ("photo-classroom-projector.webp", "Classroom with a projection screen and rows of desks"),
    },
    {
        "slug": "manufacturing", "title": "Manufacturing",
        "short": "Plants, design teams and suppliers connected around the clock.",
        "lead": "Plants, design teams and suppliers connected, from product review to dispatch.",
        "card_img": "photo-factory-robots.webp", "hero": {"image": "photo-factory-robots.webp"},
        "points": ["Quality checks and product reviews with remote plants",
                   "Shorter design cycles with offshore and partner teams",
                   "Supply-chain meetings that run across time zones",
                   "Phone systems that cover offices and shop floors"],
        "solutions": ["video-collaboration", "unified-communications"],
        "photo": ("still-presenter.webp", "Presenter explaining a chart on a large screen"),
    },
    {
        "slug": "healthcare", "title": "Healthcare",
        "short": "Specialists, care teams and patients connected across sites.",
        "lead": "Specialists, care teams and patients connected by video, phone, chat and email.",
        "card_img": "still-healthcare-call.webp", "hero": {"video": ("v-ind", "clip-healthcare-call.mp4", "poster-clip-healthcare-call.webp")},
        "points": ["Specialists and care teams connected across sites",
                   "Patient contact by phone, chat, email and video",
                   "Fewer missed appointments with better follow-up",
                   "Remote access to specialists for preventive and chronic care"],
        "solutions": ["contact-centres", "video-collaboration"],
        "photo": ("photo-doctor-consultation.webp", "Doctor in a consultation with a patient at a desk"),
    },
]

ARTICLE_META = {
    "huddle-room-video-setup": {"img": "photo-meeting-room-display.webp", "tag": "Meeting rooms"},
    "cloud-or-on-premise-phone-system": {"img": "photo-desk-headset.webp", "tag": "Phone systems"},
    "planning-a-virtual-town-hall": {"img": "photo-conference-microphone.webp", "tag": "Events"},
}


# ---------------------------------------------------------------------
# v4: technology partners. The client confirmed ZeroMiles is an official
# partner of every brand listed. Logos are trademarks of their owners and
# are shown only to identify the partnership (see assets/CREDITS.md).
# slug: display name. Logo file: /assets/img/partners/<slug>.png
# ---------------------------------------------------------------------
PARTNERS = {
    "neat": "Neat", "poly": "HP Poly", "cisco": "Cisco", "logitech": "Logitech", "yealink": "Yealink",
    "aver": "AVer", "kramer": "Kramer", "peoplelink": "PeopleLink", "att": "AT&T", "lifesize": "Lifesize",
    "avaya": "Avaya", "zoom": "Zoom", "asttecs": "astTECS", "grandstream": "Grandstream", "matrix": "Matrix",
    "acefone": "Acefone", "webex": "Cisco Webex", "teams": "Microsoft Teams", "google-meet": "Google Meet",
    "sennheiser": "Sennheiser", "shure": "Shure", "biamp": "Biamp", "audac": "AUDAC", "xilica": "Xilica",
    "qsc": "QSC", "extron": "Extron", "barco": "Barco", "wyrestorm": "WyreStorm", "bosch": "Bosch",
    "epson": "Epson", "viewsonic": "ViewSonic", "sony": "Sony", "optoma": "Optoma", "samsung": "Samsung",
    "lg": "LG", "newline": "Newline", "benq": "BenQ", "unilumen": "Unilumin", "absen": "Absen",
}

# key, title, one-line description, partner slugs (order as given by the client)
PARTNER_CATS = [
    ("video-conferencing", "Video conferencing",
     "Room systems, video bars and cameras for every size of room.",
     ["neat", "poly", "cisco", "logitech", "yealink", "aver", "kramer", "peoplelink", "att", "lifesize"]),
    ("unified-communications", "Unified communications",
     "IP-PBX, cloud calling and desk phones, on premises or in the cloud.",
     ["avaya", "zoom", "asttecs", "grandstream", "matrix"]),
    ("contact-centre", "Contact centre",
     "Inbound and outbound contact-centre platforms and cloud telephony.",
     ["avaya", "acefone", "zoom"]),
    ("meeting-platforms", "Meeting platforms",
     "The cloud services your rooms join, certified and set up for one-touch join.",
     ["zoom", "webex", "teams", "google-meet"]),
    ("boardroom-automation", "Boardroom automation and audio",
     "Microphones, DSP, switching, control and wireless presentation.",
     ["sennheiser", "shure", "biamp", "yealink", "audac", "xilica", "qsc", "extron", "kramer", "barco",
      "wyrestorm", "cisco", "peoplelink", "bosch"]),
    ("projectors-displays", "Projectors and displays",
     "Projectors, professional displays and interactive flat panels.",
     ["epson", "viewsonic", "sony", "optoma", "samsung", "lg", "newline", "benq"]),
    ("led-walls", "LED walls",
     "Direct-view LED for boardrooms, auditoriums and experience centres.",
     ["unilumen", "absen"]),
]

SOLUTION_PARTNERS = {
    "video-collaboration": ["video-conferencing", "meeting-platforms"],
    "unified-communications": ["unified-communications"],
    "contact-centres": ["contact-centre"],
    "collaboration-spaces": ["boardroom-automation", "projectors-displays", "led-walls"],
}

# ---------------------------------------------------------------------
# v4: meeting spaces, smallest to largest. Brand lists are typical
# choices from the partner list, not a fixed bill of materials.
# ---------------------------------------------------------------------
SPACES = [
    {"slug": "small-meeting-space", "title": "Small meeting space", "size": "2 to 4 people",
     "short": "Focus rooms and pods for quick calls, with one display and an all-in-one video bar.",
     "lead": "A focus room or pod where two to four people can join a call in seconds, without anyone setting anything up.",
     "facts": [("Display", "One 43 to 55 inch screen"), ("Camera", "All-in-one video bar"),
               ("Audio", "Built into the video bar"), ("Control", "Touch panel with one-touch join")],
     "brands": ["neat", "logitech", "yealink", "poly"]},
    {"slug": "huddle-room", "title": "Huddle room", "size": "4 to 6 people",
     "short": "A wall display, a wide-angle video bar and one-touch join for Teams, Zoom or Google Meet.",
     "lead": "A small team room around one screen, with a wide-angle camera so everyone at the table is in frame.",
     "facts": [("Display", "One 55 to 65 inch screen"), ("Camera", "Wide-angle video bar with auto-framing"),
               ("Audio", "Video bar, plus a table microphone if needed"), ("Sharing", "Wireless, with or without a cable")],
     "brands": ["neat", "poly", "logitech", "yealink", "aver"]},
    {"slug": "medium-meeting-room", "title": "Medium meeting room", "size": "6 to 12 people",
     "short": "Camera at eye level, ceiling or table microphones, wireless sharing and a booking panel.",
     "lead": "The everyday conference room: clear sound from every seat, a camera that frames whoever is speaking, and a panel outside that shows if it is free.",
     "facts": [("Display", "One or two 65 to 75 inch screens"), ("Camera", "Speaker-framing camera at eye level"),
               ("Audio", "Ceiling or table microphones with DSP"), ("Control", "Touch panel and room-booking display")],
     "brands": ["cisco", "poly", "yealink", "shure", "sennheiser"]},
    {"slug": "boardroom", "title": "Boardroom", "size": "12 to 24 people",
     "short": "Dual displays or a video wall, speaker-tracking cameras, ceiling microphones and one control panel.",
     "lead": "A long-table room for leadership meetings and board calls, where cameras follow the speaker and one panel runs the room.",
     "facts": [("Display", "Dual displays, a video wall or LED"), ("Camera", "Two or more cameras with speaker tracking"),
               ("Audio", "Ceiling microphone arrays, DSP and in-ceiling speakers"), ("Control", "Single panel for video, audio, lights and blinds")],
     "brands": ["cisco", "shure", "biamp", "qsc", "extron", "barco"]},
    {"slug": "conference-training-room", "title": "Conference and training room", "size": "20 to 80 people", "pos": "right",
     "short": "Presenter tracking, large displays or projection, voice lift, and recording for remote learners.",
     "lead": "Rooms for training, classes and all-hands sessions, where the presenter is seen and heard clearly in the room and online.",
     "facts": [("Display", "Projection or large displays, plus confidence monitors"), ("Camera", "Presenter-tracking and audience cameras"),
               ("Audio", "Voice lift, wireless microphones and DSP"), ("Extras", "Recording, streaming and interactive panels")],
     "brands": ["epson", "newline", "aver", "sennheiser", "kramer", "audac"]},
    {"slug": "auditorium", "title": "Auditorium", "size": "80 people and more",
     "short": "LED walls, multi-camera production, line-array audio and hybrid streaming for town halls and events.",
     "lead": "Town halls, launches and conferences that play to a full hall and to remote viewers at the same time.",
     "facts": [("Display", "Direct-view LED wall or high-brightness projection"), ("Camera", "Multi-camera production with a switcher"),
               ("Audio", "Line-array speakers, wireless microphones and a mixing desk"), ("Extras", "Streaming to Teams, Zoom or YouTube, interpretation")],
     "brands": ["absen", "unilumen", "sony", "shure", "bosch", "qsc"]},
]

# Hero reel timing (seconds): each space clip runs REEL_SEG, crossfaded by REEL_FADE.
REEL_SEG = 4.0
REEL_FADE = 0.6
