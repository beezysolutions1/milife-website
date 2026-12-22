# 360° virtual tour: scenes from the client's 3DVista tours, one per campus
# ("360 milife kottakkal" and the Chinakkal "Web" export).
# Each scene is a cube map in images/360/<key>/{f,r,b,l,u,d}.jpg plus a thumbnail images/360/<key>/t.webp.
# key = first 8 hex chars of the 3DVista panorama id.

# Campuses, shown as a switch above the place list (and inside VR).
LOCATIONS = [
    ("kottakkal", ("Kottakkal", "كوتاكال")),
    ("chinakkal", ("Chinakkal", "تشيناكال")),
]

# (group id, location, (en, ar))
GROUPS = [
    ("campus", "kottakkal", ("Campus", "الحرم")),
    ("therapy", "kottakkal", ("Therapy & rehabilitation", "العلاج والتأهيل")),
    ("rooms", "kottakkal", ("Rooms & villas", "الغرف والفلل")),
    ("ch-campus", "chinakkal", ("Campus", "الحرم")),
    ("ch-therapy", "chinakkal", ("Therapy & treatment", "العلاج")),
    ("ch-rooms", "chinakkal", ("Rooms & suites", "الغرف والأجنحة")),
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
]

# Opening pitch (degrees) for scenes that should start looking down, e.g. drone shots.
PITCH = {"e844e8cb": -32, "e74595b5": -22, "e355439b": -15, "e4a27b75": -8}

# Opening direction (degrees, + = right) where the photo's front is a plain wall.
YAW = {"e355439b": 100, "e4a27b75": 80, "e4bbe807": 160, "e4bbff47": 25, "e22072e0": 220, "e4a6302e": 120,
       "e4b8ed3c": 340, "e4bbdb0e": 125, "e4bbd5f2": 140, "e4bbc324": 100, "e4a61ab4": 260, "e4bbf083": 100,
       "14b73085": 140, "bf0ccb37": 220, "e4ba2da5": 120, "1f13a302": 100, "e4ba2af8": 140, "e4b8601e": 100,
       "e4bb0889": 180}


def loc_of(group):
    return next(l for g, l, _ in GROUPS if g == group)
