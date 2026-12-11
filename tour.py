# 360° virtual tour: scenes from the client's 3DVista tour ("360 milife kottakkal").
# Each scene is a cube map in images/360/<key>/{f,r,b,l,u,d}.jpg plus a thumbnail images/360/<key>/t.webp.
# key = first 8 hex chars of the 3DVista panorama id.

GROUPS = [
    ("campus", ("Campus", "الحرم")),
    ("therapy", ("Therapy & rehabilitation", "العلاج والتأهيل")),
    ("rooms", ("Rooms & villas", "الغرف والفلل")),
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
]

# Opening pitch (degrees) for scenes that should start looking down, e.g. drone shots.
PITCH = {"e844e8cb": -32, "e74595b5": -22}
