# 360° virtual tour: scenes from the client's 3DVista tours, one per campus
# ("360 milife kottakkal" and the Chinakkal and Valanchery "Web" exports).
# Each scene is a cube map in images/360/<key>/{f,r,b,l,u,d}.jpg plus a thumbnail images/360/<key>/t.webp.
# key = first 8 hex chars of the 3DVista panorama id.

# Campuses, shown as a switch above the place list (and inside VR).
LOCATIONS = [
    ("kottakkal", ("Kottakkal", "كوتاكال")),
    ("valanchery", ("Perashannoor", "بيراشانور")),   # Drive folder "Valanchery" = the Perashannoor (Kuttippuram) campus
    ("chinakkal", ("Puthur", "بوتور")),              # Drive folder "Chinakkal" = the Puthur campus
]

# (group id, location, (en, ar))
GROUPS = [
    ("campus", "kottakkal", ("Campus", "الحرم")),
    ("therapy", "kottakkal", ("Therapy & rehabilitation", "العلاج والتأهيل")),
    ("rooms", "kottakkal", ("Rooms & villas", "الغرف والفلل")),
    ("ch-campus", "chinakkal", ("Campus", "الحرم")),
    ("ch-therapy", "chinakkal", ("Therapy & treatment", "العلاج")),
    ("ch-rooms", "chinakkal", ("Rooms & suites", "الغرف والأجنحة")),
    ("va-campus", "valanchery", ("Campus", "الحرم")),
    ("va-therapy", "valanchery", ("Therapy & rehabilitation", "العلاج والتأهيل")),
    ("va-rooms", "valanchery", ("Villas & suites", "الفلل والأجنحة")),
    # "walk" places are reached only by in-scene arrows: their photo is already listed under another name
    ("walk", "kottakkal", ("", "")),
]

# (key, group, (en, ar))
SCENES = [
    ("e844e8cb", "campus", ("Aerial view", "منظر جوي")),
    ("e74595b5", "campus", ("Aerial view 2", "منظر جوي 2")),
    ("eebd91e5", "campus", ("Arrival bay", "منطقة الوصول")),
    ("eeba41dd", "campus", ("Reception", "الاستقبال")),
    ("eeba5d79", "campus", ("Restaurant", "المطعم")),
    ("8bf9e21d", "campus", ("Corridor", "الممر")),
    ("ecda9e69", "campus", ("Corridor 1", "الممر 1")),
    ("eebd688e", "campus", ("Corridor 2", "الممر 2")),
    ("eebe270c", "campus", ("Villa area", "منطقة الفلل")),
    ("eeba02d1", "campus", ("Pool-side villa", "فيلا بجانب المسبح")),
    ("eebd8c65", "therapy", ("Open gym", "الصالة الرياضية المفتوحة")),
    ("eeba1761", "therapy", ("Physiotherapy room 2", "غرفة العلاج الطبيعي 2")),
    ("22284d61", "therapy", ("Physiotherapy treatment room 1", "غرفة العلاج الطبيعي 1")),
    ("eebe0c5e", "therapy", ("Physiotherapy room 3", "غرفة العلاج الطبيعي 3")),
    ("eebdf705", "therapy", ("Occupational therapy", "العلاج الوظيفي")),
    ("eebddcdb", "therapy", ("Speech therapy room", "غرفة علاج النطق")),
    ("eebe01b2", "therapy", ("Paediatric room", "غرفة الأطفال")),
    ("eebe61e1", "therapy", ("Treatment pool", "مسبح العلاج")),
    ("257a8581", "therapy", ("Ayurveda treatment room", "غرفة علاج الأيورفيدا")),
    ("eeba7d4c", "rooms", ("Ruby room", "غرفة روبي")),
    ("eebad871", "rooms", ("Ruby room balcony", "شرفة غرفة روبي")),
    ("21346e45", "rooms", ("Ruby room, 2nd floor", "غرفة روبي، الطابق الثاني")),
    ("eebaa7e6", "rooms", ("Emerald bedroom 1", "غرفة نوم إميرالد 1")),
    ("83da1849", "rooms", ("Emerald bedroom 2", "غرفة نوم إميرالد 2")),
    ("bd692d57", "rooms", ("Emerald bedroom with balcony 1", "غرفة نوم إميرالد مع شرفة 1")),
    ("8bf966ad", "rooms", ("Emerald bedroom with balcony 2", "غرفة نوم إميرالد مع شرفة 2")),
    ("bd69a51c", "rooms", ("Emerald double living room with balcony", "غرفة معيشة إميرالد المزدوجة مع شرفة")),
    ("eebd62fa", "walk", ("Emerald double living room", "غرفة معيشة إميرالد المزدوجة")),
    ("03e2df16", "rooms", ("Platinum room 2", "غرفة بلاتينيوم 2")),
    ("eebd978e", "rooms", ("Platinum villa living room", "غرفة معيشة فيلا بلاتينيوم")),
    ("eeba0d9a", "rooms", ("Diamond suite villa", "فيلا جناح دايموند")),
    ("eebcad26", "rooms", ("Diamond suite villa living room", "غرفة معيشة فيلا جناح دايموند")),
    ("eeba7820", "rooms", ("Diamond suite room 1", "غرفة جناح دايموند 1")),
    ("eeba12bc", "rooms", ("Diamond suite bedroom 2", "غرفة نوم جناح دايموند 2")),
    ("8bf8edd0", "rooms", ("Diamond villa bedroom 1", "غرفة نوم فيلا دايموند 1")),
    ("8bff094f", "rooms", ("Diamond villa bedroom 2", "غرفة نوم فيلا دايموند 2")),
    ("8a2704a9", "rooms", ("Diamond villa living room", "غرفة معيشة فيلا دايموند")),
    ("877265e5", "rooms", ("Diamond villa dining area", "منطقة الطعام في فيلا دايموند")),
    # Chinakkal. For now these are built from the export's 1536 px preview panoramas
    # (media/panorama_<id>_hd_t.jpg); the full-quality tiles were missing from the upload.
    ("e355439b", "ch-campus", ("Campus from above", "الحرم من الأعلى")),
    ("e4a27b75", "ch-campus", ("Puthur from above", "بوتور من الأعلى")),
    ("e4bbe807", "ch-campus", ("Arrival bay", "منطقة الوصول")),
    ("e4bbff47", "ch-campus", ("Reception", "الاستقبال")),
    ("e22072e0", "ch-campus", ("Corridor 1", "الممر 1")),
    ("e4a6302e", "ch-campus", ("Corridor 2", "الممر 2")),
    ("e4b8ed3c", "ch-campus", ("Garden", "الحديقة")),
    ("e4bbdb0e", "ch-campus", ("Restaurant entrance", "مدخل المطعم")),
    ("e4bbd5f2", "ch-campus", ("Restaurant", "المطعم")),
    ("e4bbc324", "ch-therapy", ("Physiotherapy", "العلاج الطبيعي")),
    ("e4a61ab4", "ch-therapy", ("Treatment room", "غرفة العلاج")),
    ("e4bbf083", "ch-rooms", ("Silver room", "غرفة سيلفر")),
    ("14b73085", "ch-rooms", ("Gold room", "غرفة جولد")),
    ("bf0ccb37", "ch-rooms", ("Gold bedroom", "غرفة نوم جولد")),
    ("e4ba2da5", "ch-rooms", ("Gold, living room", "جولد، غرفة المعيشة")),
    ("e4ba2af8", "ch-rooms", ("Platinum room 1", "غرفة بلاتينيوم 1")),
    ("e4b8601e", "ch-rooms", ("Platinum room 2", "غرفة بلاتينيوم 2")),
    ("e4b882f9", "ch-rooms", ("Platinum, living room", "بلاتينيوم، غرفة المعيشة")),
    ("e4bb0889", "ch-rooms", ("Platinum, kitchen", "بلاتينيوم، المطبخ")),
    ("e3d5eed7", "va-campus", ("Campus from above", "الحرم من الأعلى")),
    ("e46206b4", "va-campus", ("Perashannoor from above", "بيراشانور من الأعلى")),
    ("e4625131", "va-campus", ("Entrance", "المدخل")),
    ("e462a47e", "va-campus", ("Arrival", "منطقة الوصول")),
    ("e46287d5", "va-campus", ("Reception", "الاستقبال")),
    ("e462832b", "va-campus", ("Lobby", "الردهة")),
    ("e462ae9a", "va-campus", ("Restaurant", "المطعم")),
    ("e4629d1a", "va-campus", ("Pool 1", "المسبح 1")),
    ("e462f24b", "va-campus", ("Pool 2", "المسبح 2")),
    ("e461fca6", "va-campus", ("Room corridor", "ممر الغرف")),
    ("e36d64d1", "va-campus", ("Corridor & stairs", "الممر والدرج")),
    ("e4627da0", "va-therapy", ("Physiotherapy garden", "حديقة العلاج الطبيعي")),
    ("e462a6db", "va-therapy", ("Physiotherapy room 1", "غرفة العلاج الطبيعي 1")),
    ("e462ab81", "va-therapy", ("Physiotherapy room 2", "غرفة العلاج الطبيعي 2")),
    ("1d856608", "va-therapy", ("Treatment room", "غرفة العلاج")),
    ("e462e93d", "va-rooms", ("Villa lane", "ممر الفلل")),
    ("e461a3b8", "va-rooms", ("Villas", "الفلل")),
    ("071cc80b", "va-rooms", ("Villa 4", "الفيلا 4")),
    ("05b41d00", "va-rooms", ("Villa 5", "الفيلا 5")),
    ("e461a7f8", "va-rooms", ("Double villa", "الفيلا المزدوجة")),
    ("e4624e6e", "va-rooms", ("Double villa, living room", "الفيلا المزدوجة، غرفة المعيشة")),
    ("e461899c", "va-rooms", ("Double villa, bedroom 1", "الفيلا المزدوجة، غرفة النوم 1")),
    ("e461c5c5", "va-rooms", ("Double villa, bedroom 2", "الفيلا المزدوجة، غرفة النوم 2")),
    ("e4629f44", "va-rooms", ("Premium deluxe villa", "فيلا بريميوم ديلوكس")),
    ("e4618268", "va-rooms", ("Premium deluxe villa, living room", "فيلا بريميوم ديلوكس، غرفة المعيشة")),
    ("e461f137", "va-rooms", ("Premium deluxe villa, bedroom", "فيلا بريميوم ديلوكس، غرفة النوم")),
    ("88d569d6", "va-rooms", ("Premium suite, living room", "جناح بريميوم، غرفة المعيشة")),
    ("8abbbe69", "va-rooms", ("Premium suite, bedroom", "جناح بريميوم، غرفة النوم")),
    ("8ab372ac", "va-rooms", ("Premium suite, balcony", "جناح بريميوم، الشرفة")),
    ("8abc3735", "va-rooms", ("Suite 1, living room", "الجناح 1، غرفة المعيشة")),
    ("8abc4b92", "va-rooms", ("Suite 1, bedroom", "الجناح 1، غرفة النوم")),
    ("e46279fe", "va-rooms", ("Suite 2, living room", "الجناح 2، غرفة المعيشة")),
    ("e46225fe", "va-rooms", ("Suite 2, bedroom", "الجناح 2، غرفة النوم")),
]

# Opening view and walk-through arrows come from the client's own 3DVista tours (see tour_nav.py).
from tour_nav import CAM, LINKS  # noqa: E402

PITCH = {k: p for k, (y, p) in CAM.items()}
YAW = {k: y for k, (y, p) in CAM.items()}


def loc_of(group):
    return next(l for g, l, _ in GROUPS if g == group)

# Places whose 512px source faces were enlarged x4 (512 -> 2048) with Real-ESRGAN (AI), approved as a stopgap
# until the client sends the original 360° photos. Replace these with real originals when they arrive.
AI_UPSCALED = {
    "05b41d00", "14b73085", "1d856608", "8ab372ac", "8abbbe69", "8abc3735",
    "8abc4b92", "bf0ccb37", "e22072e0", "e355439b", "e36d64d1", "e3d5eed7",
    "e4618268", "e461899c", "e461a3b8", "e461a7f8", "e461c5c5", "e461f137",
    "e461fca6", "e46206b4", "e46225fe", "e4624e6e", "e4625131", "e46279fe",
    "e4627da0", "e462832b", "e46287d5", "e4629d1a", "e4629f44", "e462a47e",
    "e462a6db", "e462ab81", "e462ae9a", "e462e93d", "e462f24b", "e4a27b75",
    "e4a61ab4", "e4a6302e", "e4b8601e", "e4b882f9", "e4b8ed3c", "e4ba2af8",
    "e4ba2da5", "e4bb0889", "e4bbc324", "e4bbd5f2", "e4bbdb0e", "e4bbe807",
    "e4bbf083", "e4bbff47",
}

# Places whose Milife sign was rebuilt from the official logo after upscaling (the AI had garbled the
# lettering). Their files changed again, so they get their own cache version.
SIGN_FIXED = {"e4625131", "e462a47e"}

