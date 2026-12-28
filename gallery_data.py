"""Campus gallery: real Milife photos from the client's Drive, grouped by campus and category.
Images live in images/gal/<campus>-NN-{640,1200,2000}.webp. The first photo of each campus is shown large."""

CAMPUSES = [
    ("kottakkal", ("Kottakkal", "كوتاكال")),
    ("perashannoor", ("Perashannoor", "بيراشانور")),
    ("puthur", ("Puthur", "بوتور")),
]

CATS = [
    ("all", ("All", "الكل")),
    ("campus", ("Campus", "الحرم")),
    ("rooms", ("Rooms", "الغرف")),
    ("therapy", ("Therapy", "العلاج")),
    ("dining", ("Dining", "المطعم")),
]

LBL = {
    "campus": ("Choose a campus", "اختر الحرم"),
    "show": ("Show photos of", "عرض صور"),
    "tour": ("Walk through %s in 360°", "تجوّل في %s بزاوية 360°"),
}

def _p(c, n, k, en, ar):
    return dict(c=c, f=f"{c}-{n:02d}", k=k, cap=(en, ar))

PHOTOS = [
    # Kottakkal
    _p("kottakkal", 2, "campus", "Villa lanes from above", "ممرات الفلل من الأعلى"),
    _p("kottakkal", 1, "campus", "Swimming pool and main building", "المسبح والمبنى الرئيسي"),
    _p("kottakkal", 4, "campus", "Main building and courtyard", "المبنى الرئيسي والفناء"),
    _p("kottakkal", 3, "campus", "Villa lane at night", "ممر الفلل ليلًا"),
    _p("kottakkal", 5, "rooms", "Ruby Room", "غرفة روبي"),
    _p("kottakkal", 6, "rooms", "Emerald Room seating area", "جلسة غرفة إيميرالد"),
    _p("kottakkal", 7, "rooms", "Platinum Villa bedroom", "غرفة نوم فيلا بلاتينوم"),
    _p("kottakkal", 8, "rooms", "Platinum Villa living room", "صالة فيلا بلاتينوم"),
    _p("kottakkal", 9, "rooms", "Diamond Suite Villa", "فيلا دايموند سويت"),
    _p("kottakkal", 10, "rooms", "Diamond Villa twin bedroom", "غرفة مزدوجة في فيلا دايموند"),
    _p("kottakkal", 11, "rooms", "Diamond Villa bedroom", "غرفة نوم فيلا دايموند"),
    _p("kottakkal", 12, "therapy", "Physiotherapy hall", "قاعة العلاج الطبيعي"),
    _p("kottakkal", 13, "therapy", "Rehabilitation equipment", "معدات التأهيل"),
    _p("kottakkal", 14, "dining", "Fresh hummus at the buffet", "حمّص طازج في البوفيه"),
    _p("kottakkal", 15, "dining", "Salad bar", "ركن السلطات"),
    _p("kottakkal", 16, "dining", "Restaurant buffet", "بوفيه المطعم"),
    # Perashannoor
    _p("perashannoor", 1, "campus", "Villa cottages at dusk", "أكواخ الفلل عند الغروب"),
    _p("perashannoor", 2, "campus", "Main building and gardens", "المبنى الرئيسي والحدائق"),
    _p("perashannoor", 3, "campus", "Riverside and paddy fields", "ضفة النهر وحقول الأرز"),
    _p("perashannoor", 4, "campus", "Swimming pool", "المسبح"),
    _p("perashannoor", 5, "campus", "Entrance among the palms", "المدخل بين النخيل"),
    _p("perashannoor", 12, "campus", "Physiotherapy and yoga block", "مبنى العلاج الطبيعي واليوغا"),
    _p("perashannoor", 6, "rooms", "Double room", "غرفة مزدوجة"),
    _p("perashannoor", 7, "rooms", "Twin room", "غرفة بسريرين"),
    _p("perashannoor", 8, "rooms", "Twin beds", "سريران منفصلان"),
    _p("perashannoor", 9, "rooms", "Twin room with reading lamp", "غرفة بسريرين ومصباح قراءة"),
    _p("perashannoor", 10, "rooms", "Room sitting area", "جلسة الغرفة"),
    _p("perashannoor", 11, "rooms", "In-room dining table", "طاولة طعام داخل الغرفة"),
    _p("perashannoor", 13, "dining", "Restaurant and buffet", "المطعم والبوفيه"),
    _p("perashannoor", 14, "dining", "Restaurant at night", "المطعم ليلًا"),
    _p("perashannoor", 15, "dining", "Tea over the paddy fields", "الشاي مع إطلالة على حقول الأرز"),
    # Puthur
    _p("puthur", 1, "campus", "Puthur campus from above", "حرم بوتور من الأعلى"),
    _p("puthur", 2, "campus", "Residence blocks and lawn", "مباني الإقامة والحديقة"),
    _p("puthur", 3, "campus", "Apartment balconies", "شرفات الشقق"),
    _p("puthur", 4, "rooms", "Two-bedroom apartment: living and dining", "شقة بغرفتين: المعيشة والطعام"),
    _p("puthur", 5, "rooms", "Master bedroom", "غرفة النوم الرئيسية"),
    _p("puthur", 6, "rooms", "Living room and kitchenette", "غرفة المعيشة والمطبخ الصغير"),
    _p("puthur", 7, "rooms", "Twin bedroom", "غرفة بسريرين"),
    _p("puthur", 8, "rooms", "Apartment bedroom", "غرفة نوم الشقة"),
    _p("puthur", 9, "rooms", "Apartment lounge", "صالة الشقة"),
]
