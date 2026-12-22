# 360° virtual tour: scenes from the client's 3DVista tours, one per campus
# ("360 milife kottakkal" and the Chinakkal and Valanchery "Web" exports).
# Each scene is a cube map in images/360/<key>/{f,r,b,l,u,d}.jpg plus a thumbnail images/360/<key>/t.webp.
# key = first 8 hex chars of the 3DVista panorama id.

# Campuses, shown as a switch above the place list (and inside VR).
LOCATIONS = [
    ("kottakkal", ("Kottakkal", "كوتاكال")),
    ("chinakkal", ("Chinakkal", "تشيناكال")),
    ("valanchery", ("Valanchery", "فالانشيري")),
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
]

# (key, group, (en, ar))
SCENES = [
    ("e844e8cb", "campus", ("Campus from above", "الحرم من الأعلى")),
    ("e74595b5", "campus", ("Kottakkal from above", "كوتاكال من الأعلى")),
    ("eebd91e5", "campus", ("Arrival bay", "منطقة الوصول")),
    ("eeba41dd", "campus", ("Reception", "الاستقبال")),
    ("eeba5d79", "campus", ("Restaurant", "المطعم")),
    ("eebe270c", "campus", ("Villa courtyard", "ساحة الفلل")),
    ("eeba02d1", "campus", ("Pool-side villas", "الفلل بجانب المسبح")),
    ("eebd8c65", "therapy", ("Open-air gym", "الصالة الرياضية المفتوحة")),
    ("eeba1761", "therapy", ("Physiotherapy hall", "قاعة العلاج الطبيعي")),
    ("22284d61", "therapy", ("Physiotherapy room 1", "غرفة العلاج الطبيعي 1")),
    ("eebe0c5e", "therapy", ("Physiotherapy room 2", "غرفة العلاج الطبيعي 2")),
    ("eebdf705", "therapy", ("Occupational therapy", "العلاج الوظيفي")),
    ("eebddcdb", "therapy", ("Speech therapy", "علاج النطق")),
    ("eebe01b2", "therapy", ("Paediatric therapy", "علاج الأطفال")),
    ("eebe61e1", "therapy", ("Treatment pool", "مسبح العلاج")),
    ("257a8581", "therapy", ("Ayurveda treatment room", "غرفة علاج الأيورفيدا")),
    ("eeba7d4c", "rooms", ("Ruby room", "غرفة روبي")),
    ("eebad871", "rooms", ("Ruby room balcony", "شرفة غرفة روبي")),
    ("eebaa7e6", "rooms", ("Emerald bedroom", "غرفة نوم إميرالد")),
    ("bd692d57", "rooms", ("Emerald bedroom with balcony", "غرفة نوم إميرالد مع شرفة")),
    ("eebd62fa", "rooms", ("Emerald double, living room", "إميرالد المزدوجة، غرفة المعيشة")),
    ("03e2df16", "rooms", ("Platinum room", "غرفة بلاتينيوم")),
    ("eebd978e", "rooms", ("Platinum villa, living room", "فيلا بلاتينيوم، غرفة المعيشة")),
    ("eeba0d9a", "rooms", ("Diamond suite villa", "فيلا جناح دايموند")),
    ("eebcad26", "rooms", ("Diamond suite villa, living room", "فيلا جناح دايموند، غرفة المعيشة")),
    ("eeba7820", "rooms", ("Diamond suite, twin room", "جناح دايموند، غرفة بسريرين")),
    ("8bf8edd0", "rooms", ("Diamond villa, bedroom", "فيلا دايموند، غرفة النوم")),
    ("8a2704a9", "rooms", ("Diamond villa, living room", "فيلا دايموند، غرفة المعيشة")),
    ("877265e5", "rooms", ("Diamond villa, dining area", "فيلا دايموند، منطقة الطعام")),
    # Chinakkal. For now these are built from the export's 1536 px preview panoramas
    # (media/panorama_<id>_hd_t.jpg); the full-quality tiles were missing from the upload.
    ("e355439b", "ch-campus", ("Campus from above", "الحرم من الأعلى")),
    ("e4a27b75", "ch-campus", ("Chinakkal from above", "تشيناكال من الأعلى")),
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
    ("1f13a302", "ch-rooms", ("Platinum room 1", "غرفة بلاتينيوم 1")),
    ("e4ba2af8", "ch-rooms", ("Platinum room 2", "غرفة بلاتينيوم 2")),
    ("e4b8601e", "ch-rooms", ("Platinum room 3", "غرفة بلاتينيوم 3")),
    ("e4b882f9", "ch-rooms", ("Platinum, living room", "بلاتينيوم، غرفة المعيشة")),
    ("e4bb0889", "ch-rooms", ("Platinum, kitchen", "بلاتينيوم، المطبخ")),
    ("e3d5eed7", "va-campus", ("Campus from above", "الحرم من الأعلى")),
    ("e46206b4", "va-campus", ("Valanchery from above", "فالانشيري من الأعلى")),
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

# Opening pitch (degrees) for scenes that should start looking down, e.g. drone shots.
PITCH = {"e844e8cb": -32, "e74595b5": -22, "e355439b": -15, "e4a27b75": -8,
         "e3d5eed7": -30, "e46206b4": -8, "e462ae9a": -5, "e4629d1a": -5, "e462f24b": -5, "1d856608": -5, "e4624e6e": -5, "e461899c": -5, "e461c5c5": -5, "e4618268": -5, "e461f137": -5, "8abbbe69": -5, "8abc4b92": -5, "e46225fe": -5}

# Opening direction (degrees, + = right) where the photo's front is a plain wall.
YAW = {"e355439b": 100, "e4a27b75": 80, "e4bbe807": 160, "e4bbff47": 25, "e22072e0": 220, "e4a6302e": 120,
       "e4b8ed3c": 340, "e4bbdb0e": 125, "e4bbd5f2": 140, "e4bbc324": 100, "e4a61ab4": 260, "e4bbf083": 100,
       "14b73085": 140, "bf0ccb37": 220, "e4ba2da5": 120, "1f13a302": 100, "e4ba2af8": 140, "e4b8601e": 100,
       "e4bb0889": 180,
       "e3d5eed7": -100, "e4625131": -75, "e462a47e": 112, "e46287d5": -120, "e462832b": -100, "e462ae9a": -70, "e4629d1a": 140, "e462f24b": 90, "e461fca6": 150, "e36d64d1": -105, "e462ab81": 60, "1d856608": 120, "e462e93d": 67, "e461a3b8": 37, "071cc80b": 100, "e461a7f8": 97, "e4624e6e": -30, "e461899c": 82, "e461c5c5": 170, "e4629f44": 30, "e4618268": 150, "e461f137": 120, "88d569d6": 67, "8abbbe69": -37, "8ab372ac": 45, "8abc3735": -45, "8abc4b92": 120, "e46279fe": 60, "e46225fe": 120}


def loc_of(group):
    return next(l for g, l, _ in GROUPS if g == group)
