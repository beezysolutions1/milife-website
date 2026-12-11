#!/usr/bin/env python3
"""Build ar.html (Arabic, right-to-left) from index.html (English).

Run after every change to index.html:  python3 build_ar.py
The English page is the single source of truth; this script swaps the text,
direction, language metadata and internal links. It fails loudly if an English
phrase it expects is missing, so the two pages can never silently drift apart.
"""
import re
import sys

SRC, OUT = "index.html", "ar.html"
BRAND_AR = "ماي لايف مدسيتي"
PHONE = "+91 9526 360 000"

# ---- <head> ---------------------------------------------------------------
HEAD = [
    ('<html lang="en" dir="ltr">', '<html lang="ar" dir="rtl">'),
    ('<title>Ayurveda &amp; Rehabilitation Centre in Kerala | Milife</title>',
     '<title>مركز الأيورفيدا والتأهيل في كيرالا | ماي لايف مدسيتي</title>'),
    ('content="Stroke, spine and child rehab with authentic Ayurveda in Kottakkal, Kerala. Trusted by 30,000+ patients from India and the GCC. WhatsApp us."',
     'content="تأهيل ما بعد الجلطة الدماغية وإصابات العمود الفقري وتأهيل الأطفال مع الأيورفيدا الأصيلة في كوتاكال، كيرالا. موثوق من أكثر من 30,000 مريض من الهند ودول الخليج. راسلنا على واتساب."'),
    ('<link rel="canonical" href="https://www.milifemedicity.com/en" />',
     '<link rel="canonical" href="https://www.milifemedicity.com/ar" />'),
    ('<meta property="og:locale" content="en_IN" />', '<meta property="og:locale" content="ar_AR" />'),
    ('<meta property="og:locale:alternate" content="ar_AR" />', '<meta property="og:locale:alternate" content="en_IN" />'),
    ('content="Ayurveda &amp; Rehabilitation Centre in Kerala | Milife Medicity"',
     'content="مركز الأيورفيدا والتأهيل في كيرالا | ماي لايف مدسيتي"'),
    ('content="Stroke, spine and child rehabilitation with authentic Ayurveda in Kottakkal, Kerala. Trusted by families from Saudi Arabia, Oman, the UAE, Qatar, Kuwait and Bahrain."',
     'content="تأهيل ما بعد الجلطة الدماغية وإصابات العمود الفقري وتأهيل الأطفال مع الأيورفيدا الأصيلة في كوتاكال، كيرالا. موثوق من عائلات من السعودية وعُمان والإمارات وقطر والكويت والبحرين."'),
    ('<meta property="og:url" content="https://www.milifemedicity.com/en" />',
     '<meta property="og:url" content="https://www.milifemedicity.com/ar" />'),
    ('content="The Milife Medicity campus in Kottakkal, Kerala at dusk"',
     'content="حرم ماي لايف مدسيتي في كوتاكال، كيرالا عند الغروب"'),
    # Arabic typeface: Cairo (as on milife.adnora.in), IBM Plex Sans Arabic fallback
    ('family=Cormorant+Garamond:ital,wght@0,500;0,600;1,400;1,500&amp;family=Inter:wght@400..700&amp;family=Outfit:wght@300;400;500;600;700',
     'family=Cairo:wght@300..700&amp;family=IBM+Plex+Sans+Arabic:wght@400;500;600&amp;family=Cormorant+Garamond:ital,wght@0,500;0,600;1,400;1,500&amp;family=Inter:wght@400..700&amp;family=Outfit:wght@300;400;500;600;700'),
]

# ---- attributes (alt / aria-label) ------------------------------------------
ATTR = [
    ("Milife Medicity home", "الصفحة الرئيسية لماي لايف مدسيتي"),
    ('alt="Milife Medicity"', f'alt="{BRAND_AR}"'),
    ('aria-label="Main"', 'aria-label="القائمة الرئيسية"'),
    ('aria-label="Open menu"', 'aria-label="فتح القائمة"'),
    ("The Milife Medicity main campus in Kottakkal, Kerala: laterite buildings around a stone courtyard at sunrise",
     "الحرم الرئيسي لماي لايف مدسيتي في كوتاكال، كيرالا: مبانٍ من حجر اللاتيريت حول فناء حجري عند شروق الشمس"),
    ("Patients exercising with physiotherapists in the Milife Medicity rehabilitation hall",
     "مرضى يتمرنون مع أخصائيي العلاج الطبيعي في قاعة التأهيل بماي لايف مدسيتي"),
    ("A Milife physiotherapist guides a patient through a leg-raise exercise",
     "أخصائية علاج طبيعي في ماي لايف ترشد مريضًا خلال تمرين رفع الساق"),
    ('aria-label="Hero photos"', 'aria-label="صور الواجهة"'),
    ('aria-label="Photo 1"', 'aria-label="الصورة 1"'),
    ('aria-label="Photo 2"', 'aria-label="الصورة 2"'),
    ('aria-label="Photo 3"', 'aria-label="الصورة 3"'),
    ('aria-label="Milife Medicity in numbers"', 'aria-label="ماي لايف مدسيتي بالأرقام"'),
    ('aria-label="Rated 4.5 out of 5 on Google. Read the reviews"', 'aria-label="تقييم 4.5 من 5 على Google. اقرأ المراجعات"'),
    ('aria-label="Show recovery pathways for"', 'aria-label="اعرض مسارات التعافي حسب"'),
    ("Dr. Shajith Rajan, Chief Physician and Stroke Director at Milife Medicity", "د. شاجيث راجان، كبير الأطباء ومدير وحدة الجلطات في ماي لايف مدسيتي"),
    ("Dr. Samja Kizhakethil, Chief Physician at Milife Medicity", "د. سامجا كيزاكيثيل، كبيرة الأطباء في ماي لايف مدسيتي"),
    ("Dr. Rajesh, Chief Physician and Rehab Specialist at Milife Medicity", "د. راجيش، كبير الأطباء وأخصائي التأهيل في ماي لايف مدسيتي"),
    ("Dr. Haseebu Rahman, Physiotherapy Head at Milife Medicity", "د. حسيبو رحمن، رئيس قسم العلاج الطبيعي في ماي لايف مدسيتي"),
    ("The laterite buildings and stone courtyard of the Milife Medicity main campus in Kottakkal at sunrise",
     "مباني اللاتيريت والفناء الحجري في الحرم الرئيسي لماي لايف مدسيتي في كوتاكال عند الشروق"),
    ("The Milife Medicity Perashannoor campus entrance lit at night among palms and gardens",
     "مدخل حرم ماي لايف مدسيتي في بيراشانور مضاءً ليلًا بين النخيل والحدائق"),
    ("The Milife Medicity Puthur campus, two buildings joined by a sweeping steel roof at dusk",
     "حرم ماي لايف مدسيتي في بوتور: مبنيان يجمعهما سقف فولاذي منحنٍ عند الغروب"),
    ('aria-label="4.5 out of 5 stars"', 'aria-label="4.5 من 5 نجوم"'),
    ('aria-label="Google reviews from Milife Medicity patients"', 'aria-label="مراجعات Google من مرضى ماي لايف مدسيتي"'),
    ('aria-label="5 out of 5 stars"', 'aria-label="5 من 5 نجوم"'),
    ('aria-label="WhatsApp us"', 'aria-label="راسلنا على واتساب"'),
    ('aria-label="Contact Milife"', 'aria-label="تواصل مع ماي لايف"'),
    ('aria-label="Call Milife Medicity"', 'aria-label="اتصل بماي لايف مدسيتي"'),
    ('aria-label="WhatsApp"', 'aria-label="واتساب"'),
]

# Review authors (alt text and names)
NAMES = [
    ("Saba Masood", "صبا مسعود"), ("Said Al-Baloushi", "سعيد البلوشي"), ("Basil Chackochan", "باسل تشاكوتشان"),
    ("Nasser Al Busaidi", "ناصر البوسعيدي"), ("Saidalavi M.", "سيد علوي م."), ("Aisha Alazizi", "عائشة العزيزي"),
    ("Yahya Ghanmi", "يحيى غانمي"),
]

# ---- visible text: replaced as >English< so only whole text nodes change ----
TEXT = [
    ("360° Virtual Tour", "جولة افتراضية 360°"),
    ("Skip to content", "تخطَّ إلى المحتوى"),
    ("Treatments", "العلاجات"), ("Doctors", "الأطباء"), ("GCC patients", "مرضى الخليج"),
    ("Patient stories", "قصص المرضى"), ("Contact", "تواصل معنا"),
    ("Book a Consultation", "احجز استشارة"), ("WhatsApp Us", "راسلنا على واتساب"),
    ("Traditional Indian Therapy", "الطب الهندي التقليدي والعلاج بالأعشاب"),
    ("Milife Medicity,", "ماي لايف"),
    ("a haven for health.", "جنة للصحة!"),
    ("Milife Medicity is an Ayurveda and rehabilitation hospital in Kottakkal. Ayurveda, physiotherapy and natural therapies help restore function and keep you healthy.",
     "ماي لايف يقدم العلاج الهندي التقليدي الفعال الذي يحسن كفاءة الجسم وأداءه لوظائفه ويساعد على حفظ الصحة"),
    ("Medical experts. One shared purpose.", "خبير طبي. هدف واحد يجمعنا."),
    ("Trusted by families from the GCC<br />and around the globe.", "موثوق من العائلات في دول الخليج<br />وحول العالم."),
    ("Explore our care", "اكتشف رعايتنا"), ("Care starts here", "رحلة الرعاية تبدأ هنا"),
    ("Patients cared for", "مريض تلقّوا رعايتنا"), ("Medical experts", "خبير طبي"),
    ("Google rating · Read reviews", "تقييم Google · اقرأ المراجعات"),
    ("21 treatment pathways", "21 مسارًا علاجيًا"),
    ("Rehabilitation and Ayurveda programmes in Kerala. Find your condition below.",
     "برامج التأهيل والأيورفيدا في كيرالا. اختر حالتك أدناه."),
    ("All", "الكل"), ("Brain &amp; nerves", "الدماغ والأعصاب"), ("Children", "الأطفال"),
    ("Bones, joints &amp; muscles", "العظام والمفاصل والعضلات"), ("Wellness", "العافية"),
    ("Stroke Recovery", "التعافي من الجلطة الدماغية"), ("Move, speak and swallow again.", "استعد الحركة والكلام والبلع."),
    ("Spinal Cord Injury Rehabilitation", "تأهيل إصابات الحبل الشوكي"), ("Strength and independence after injury.", "القوة والاستقلالية بعد الإصابة."),
    ("Brain Injury Rehabilitation", "تأهيل إصابات الدماغ"), ("Relearn thinking, memory and movement.", "إعادة تعلّم التفكير والذاكرة والحركة."),
    ("Cerebral Palsy Rehabilitation", "تأهيل الشلل الدماغي"), ("Help your child sit, stand and walk.", "ساعد طفلك على الجلوس والوقوف والمشي."),
    ("Autism Rehabilitation Support", "دعم وتأهيل التوحد"), ("Help your child talk and connect.", "ساعد طفلك على الكلام والتواصل."),
    ("Sports Injury Rehabilitation", "تأهيل الإصابات الرياضية"), ("Return to sport safely.", "عُد إلى الرياضة بأمان."),
    ("Post-Surgery Recovery", "التعافي بعد الجراحة"), ("Get strong again after an operation.", "استعد قوتك بعد العملية."),
    ("Multiple Sclerosis Rehabilitation", "تأهيل التصلب المتعدد"), ("Less fatigue, steadier steps.", "تعب أقل وخطوات أكثر ثباتًا."),
    ("Parkinson's Rehabilitation", "تأهيل مرض باركنسون"), ("Steadier walking, more confidence.", "مشي أكثر ثباتًا وثقة أكبر."),
    ("Motor Neurone Disease Rehabilitation", "تأهيل مرض العصبون الحركي"), ("Comfort and support for the family.", "راحة ودعم للمريض والعائلة."),
    ("Muscular Dystrophy Rehabilitation", "تأهيل الضمور العضلي"), ("Keep moving for longer.", "حافظ على حركتك لفترة أطول."),
    ("Metabolic &amp; Lifestyle Disorders", "اضطرابات الأيض ونمط الحياة"), ("Doctor-guided steps to better health.", "خطوات بإشراف الطبيب نحو صحة أفضل."),
    ("Obesity Management &amp; Weight Loss", "علاج السمنة وإنقاص الوزن"), ("Safe, lasting weight loss.", "إنقاص وزن آمن ودائم."),
    ("Rejuvenation &amp; Lifestyle Programmes", "برامج التجديد ونمط الحياة"), ("Rest, reset and recharge.", "استرخِ وجدّد طاقتك."),
    ("Karkitaka Chikitsa &amp; Panchakarma", "علاج كاركيتاكا والبانشاكارما"), ("Kerala's traditional detox therapies.", "علاجات كيرالا التقليدية لتنقية الجسم."),
    ('Paralysis Rehabilitation', 'تأهيل الشلل'), ('Move, balance and do more again.', 'استعد الحركة والتوازن والاستقلالية.'),
    ('Ortho-Neuro Rehabilitation', 'تأهيل العظام والأعصاب'), ('Nerve and bone care, one team.', 'رعاية الأعصاب والعظام بفريق واحد.'),
    ('Physiotherapy', 'العلاج الطبيعي'), ('Move better, without medicines.', 'حركة أفضل دون أدوية.'),
    ('Pain Management', 'علاج الألم'), ('Less pain, more living.', 'ألم أقل، وحياة أكثر.'),
    ('Dialysis &amp; Modern Medical Support', 'غسيل الكلى والدعم الطبي الحديث'), ('Medical care alongside your recovery.', 'رعاية طبية إلى جانب تعافيك.'),
    ('Infertility Support Programmes', 'برامج دعم الخصوبة'), ('Gentle, private support for couples.', 'دعم لطيف وخاص للأزواج.'),
    ("Show all 21 pathways", "اعرض جميع المسارات الـ21"), ("See all treatments", "جميع العلاجات"),
    ("Meet our specialists", "تعرّف على أطبائنا المتخصصين"),
    ("Chief Physician &amp; Stroke Director", "كبير الأطباء ومدير وحدة الجلطات"), ("Chief Physician", "كبيرة الأطباء"),
    ("Chief Physician &amp; Rehab Specialist", "كبير الأطباء وأخصائي التأهيل"), ("Physiotherapy Head", "رئيس قسم العلاج الطبيعي"),
    ("Dr. Shajith Rajan", "د. شاجيث راجان"), ("Dr. Samja Kizhakethil", "د. سامجا كيزاكيثيل"),
    ("Dr. Rajesh", "د. راجيش"), ("Dr. Haseebu Rahman", "د. حسيبو رحمن"),
    ("Meet all our doctors", "تعرّف على جميع أطبائنا"),
    ("Three campuses across Kerala", "ثلاثة فروع في كيرالا"),
    ("Our main campus is in Kottakkal, the home of Ayurveda.", "فرعنا الرئيسي في كوتاكال، موطن الأيورفيدا."),
    ("Main campus", "الفرع الرئيسي"), ("Kottakkal", "كوتاكال"), ("Perashannoor", "بيراشانور"), ("Puthur", "بوتور"),
    ("Chenakkal, Nayadipara Road, Kerala 676510", "تشيناكال، طريق نايادي بارا، كيرالا 676510"),
    ("Kuttippuram, Kerala", "كوتيبورام، كيرالا"), ("Malappuram, Kerala", "مالابورام، كيرالا"),
    ("Open in ", "افتح في "), ("Google Maps", "خرائط Google"), ("Open in Google Maps", "افتح في خرائط Google"),
    ("Why GCC and international families choose Milife", "لماذا تختار العائلات الخليجية والدولية ماي لايف"),
    ("Ayurveda tradition, modern rehabilitation and a home-like stay.", "تقاليد الأيورفيدا، وتأهيل حديث، وإقامة كأنك في بيتك."),
    ("One team, one plan", "فريق واحد، خطة واحدة"),
    ("Doctors, therapists and Ayurveda experts plan your care together.", "يضع الأطباء والمعالجون وخبراء الأيورفيدا خطة رعايتك معًا."),
    ("Rehabilitation and Ayurveda, together", "التأهيل والأيورفيدا معًا"),
    ("Modern rehabilitation combined with gentle, natural Ayurvedic treatments.", "تأهيل حديث مع علاجات أيورفيدية طبيعية ولطيفة."),
    ("We speak your language", "نتحدث لغتك"),
    ("Arabic, English, Hindi, Malayalam, Tamil and more.", "العربية والإنجليزية والهندية والمالايالامية والتاميلية وغيرها."),
    ("We handle the hard parts", "نتولى عنك كل التفاصيل"),
    ("Visa, flights, airport pickup and admission.", "التأشيرة والطيران والاستقبال من المطار وإجراءات الدخول."),
    ("Start in 3 simple steps", "ابدأ في 3 خطوات بسيطة"), ("We're with you from your first message.", "نحن معك من أول رسالة."),
    ("Send Your Medical Report on WhatsApp", "أرسل تقريرك الطبي عبر واتساب"),
    ("Send your report", "أرسل تقريرك"), ("Share reports or scans on WhatsApp.", "شارك التقارير أو صور الأشعة عبر واتساب."),
    ("Talk to a doctor", "تحدث مع طبيب"), ("A doctor reviews it and gives honest advice.", "يراجعها الطبيب ويقدّم لك نصيحة صادقة."),
    ("Come to Kerala", "تعال إلى كيرالا"), ("We arrange your visa, travel and airport pickup.", "نرتّب لك التأشيرة والسفر والاستقبال من المطار."),
    ("What families say", "ماذا تقول العائلات"), ("Google rating", "تقييم Google"),
    ("Google review", "مراجعة Google · مترجمة"),
    ("Great experience. Therapies, staff, food and service were all excellent. The doctor is caring, the team is always ready to help, and the food feels like a five-star buffet. Highly recommended.",
     "تجربة رائعة. العلاجات والطاقم والطعام والخدمة كانت كلها ممتازة. الطبيب يهتم بمرضاه، والفريق مستعد دائمًا للمساعدة، والطعام كأنه بوفيه فندق خمس نجوم. أنصح به بشدة."),
    ("Outstanding service and exceptional patient care. The medical team showed expertise, compassion and clear communication. The hospital is clean, well-organised and truly patient-focused.",
     "خدمة متميزة ورعاية استثنائية للمرضى. أظهر الفريق الطبي خبرة وتعاطفًا وتواصلًا واضحًا. المستشفى نظيف ومنظم ويضع المريض أولًا."),
    ("Milife Medicity delivers exceptional care: advanced Ayurveda, skilled professionals and a patient-centred approach. The team made me feel comfortable, with timely updates, clean facilities and beautiful grounds.",
     "تقدّم ماي لايف مدسيتي رعاية استثنائية: أيورفيدا متقدمة، ومتخصصون مهرة، ونهج يضع المريض في المقام الأول. جعلني الفريق أشعر بالراحة، مع متابعة في الوقت المناسب، ومرافق نظيفة، وحدائق جميلة."),
    ("Dr. Vahab provided outstanding care for my father&#x27;s physiotherapy. He was always available on WhatsApp, explained everything clearly, and his calm, kind manner gave us great comfort.",
     "قدّم الدكتور وهاب رعاية متميزة في العلاج الطبيعي لوالدي. كان متاحًا دائمًا على واتساب، وشرح كل شيء بوضوح، وأسلوبه الهادئ واللطيف منحنا طمأنينة كبيرة."),
    ("Great location, beautiful surroundings and the most helpful staff. The restaurant was outstanding, the room was comfortable, and the hospitality made an excellent first impression.",
     "موقع رائع، ومحيط جميل، وطاقم متعاون جدًا. المطعم كان ممتازًا، والغرفة مريحة، وحسن الضيافة ترك انطباعًا أوليًا رائعًا."),
    ("Sincere gratitude for the excellent care and professionalism during my treatment. Kindness, patience and dedication made a real difference to my well-being.",
     "خالص الامتنان على الرعاية الممتازة والاحترافية خلال علاجي. اللطف والصبر والتفاني أحدثت فرقًا حقيقيًا في صحتي."),
    ("A great place for facilities, staff, food and treatments. Everyone takes care of us all the time. We feel welcome throughout the stay.",
     "مكان رائع من حيث المرافق والطاقم والطعام والعلاجات. الجميع يعتني بنا طوال الوقت، ونشعر بالترحيب طوال فترة الإقامة."),
    ("Read more stories", "اقرأ المزيد من القصص"),
    ("Book a consultation", "احجز استشارة"),
    ("Ready to start your recovery?", "مستعد لبدء رحلة تعافيك؟"),
    ("Tell us what happened. A Milife doctor reviews your case, and our team replies in Arabic or English.",
     "أخبرنا بما حدث. يراجع طبيب من ماي لايف حالتك، ويرد عليك فريقنا بالعربية أو الإنجليزية."),
    ("A doctor reviews your case", "طبيب يراجع حالتك"),
    ("Share reports or scans and get honest advice.", "شارك التقارير أو صور الأشعة واحصل على نصيحة صادقة."),
    ("Arabic, English, Hindi, Malayalam and more.", "العربية والإنجليزية والهندية والمالايالامية وغيرها."),
    ("We plan the journey", "نخطط لرحلتك"), ("Visa, flights, airport pickup and your stay.", "التأشيرة والطيران والاستقبال من المطار وإقامتك."),
    ("WhatsApp", "واتساب"), ("Call us", "اتصل بنا"), ("Email", "البريد الإلكتروني"),
    ("Request a consultation", "اطلب استشارة"), ("Takes under a minute. We reply on WhatsApp.", "يستغرق أقل من دقيقة. نرد عليك عبر واتساب."),
    ("Who is this for?", "لمن هذه الاستشارة؟"), ("Myself", "لنفسي"), ("A family member", "لأحد أفراد العائلة"),
    ("Full name", "الاسم الكامل"), ("Country", "الدولة"), ("WhatsApp number", "رقم الواتساب"), ("Condition", "الحالة"),
    ("Saudi Arabia", "السعودية"), ("United Arab Emirates", "الإمارات"), ("Oman", "عُمان"), ("Qatar", "قطر"),
    ("Kuwait", "الكويت"), ("Bahrain", "البحرين"), ("India", "الهند"), ("Other", "دولة أخرى"),
    ("Spinal Cord Injury", "إصابة الحبل الشوكي"), ("Brain Injury", "إصابة الدماغ"), ("Cerebral Palsy", "الشلل الدماغي"),
    ("Autism Support", "دعم التوحد"), ("Sports Injury", "إصابة رياضية"), ("Multiple Sclerosis", "التصلب المتعدد"),
    ("Parkinson's", "مرض باركنسون"), ("Motor Neurone Disease", "مرض العصبون الحركي"), ("Muscular Dystrophy", "الضمور العضلي"),
    ("Obesity &amp; Weight Loss", "السمنة وإنقاص الوزن"), ("Rejuvenation &amp; Lifestyle", "التجديد ونمط الحياة"),
    ("Not sure yet", "لست متأكدًا بعد"),
    ("Tell us briefly what happened (optional)", "أخبرنا باختصار بما حدث (اختياري)"),
    ("Request my consultation", "اطلب استشارتي"),
    ("Please add your name, country, WhatsApp number and condition.", "يرجى إدخال الاسم والدولة ورقم الواتساب والحالة."),
    ("Your details stay private and are only used to contact you.", "بياناتك تبقى خاصة ولا تُستخدم إلا للتواصل معك."),
    ("Thank you. WhatsApp is opening.", "شكرًا لك. جارٍ فتح واتساب."),
    ("Press send in WhatsApp and our team will reply soon. You can also attach reports or scans there.",
     "اضغط إرسال في واتساب وسيرد عليك فريقنا قريبًا. يمكنك أيضًا إرفاق التقارير أو صور الأشعة هناك."),
    ("Edit my details", "تعديل بياناتي"),
    ("More from Milife", "المزيد من ماي لايف"),
    ("An Ayurveda and rehabilitation hospital in Kottakkal, Kerala, the home of Ayurveda for more than a century.",
     "مستشفى للأيورفيدا والتأهيل في كوتاكال، كيرالا، موطن الأيورفيدا منذ أكثر من قرن."),
    ("Top treatments", "أبرز العلاجات"), ("All treatments", "جميع العلاجات"), ("Milife", "ماي لايف"),
    ("About us", "من نحن"), ("International &amp; GCC patients", "المرضى الدوليون ومرضى الخليج"), ("Your stay", "إقامتك"),
    ("Specialities", "التخصصات"), ("Blog", "المدونة"), ("Gallery", "معرض الصور"), ("Therapies", "العلاجات المساندة"), ("FAQ", "الأسئلة الشائعة"), ("WhatsApp &amp; phone", "واتساب وهاتف"),
    ("Milife Medicity Kottakkal", f"{BRAND_AR} كوتاكال"), ("Milife Medicity Perashannoor", f"{BRAND_AR} بيراشانور"),
    ("Milife Medicity Puthur", f"{BRAND_AR} بوتور"),
    ("© 2026 Milife Medicity. All rights reserved.", f"© 2026 {BRAND_AR}. جميع الحقوق محفوظة."),
    ("Privacy", "الخصوصية"), ("Refunds", "الاسترداد"), ("Cancellation", "الإلغاء"), ("Pricing", "الأسعار"), ("Terms", "الشروط"),
    ("WhatsApp us", "راسلنا على واتساب"),
]

# Raw snippets that span tags or need special handling
RAW = [
    ('<span>Book<span class="mb-long"> Consultation</span></span>', '<span>احجز<span class="mb-long"> استشارة</span></span>'),
    ('value="Myself"', 'value="لنفسي"'), ('value="A family member"', 'value="لأحد أفراد العائلة"'),
    # language switch: Arabic is current, English is the link
    ('<div class="lang-switch is-en" role="group" aria-label="Language"><span class="ls-thumb" aria-hidden="true"></span><span class="ls-opt is-current" aria-current="true" lang="en">English</span><a class="ls-opt" href="ar.html" lang="ar" hreflang="ar">عربي</a></div>',
     '<div class="lang-switch is-ar" role="group" aria-label="اللغة"><span class="ls-thumb" aria-hidden="true"></span><a class="ls-opt" href="index.html" lang="en" hreflang="en">English</a><span class="ls-opt is-current" aria-current="true" lang="ar">عربي</span></div>'),
]


def main():
    s = open(SRC, encoding="utf-8").read()
    missing = []

    def sub(old, new, text, count_required=True):
        if old not in text:
            if count_required:
                missing.append(old[:80])
            return text
        return text.replace(old, new)

    for o, n in HEAD + RAW:
        s = sub(o, n, s)
    for o, n in ATTR:
        s = sub(o, n, s)
    for o, n in NAMES:
        s = sub(f'alt="{o}"', f'alt="{n}"', s, False)
        s = sub(f">{o}<", f">{n}<", s)

    # visible text nodes, longest first so short words never clip long phrases
    for o, n in sorted(TEXT, key=lambda p: -len(p[0])):
        s = sub(f">{o}<", f">{n}<", s)

    s = s.replace('aria-label="Call +91 9526 360 000"', 'aria-label="اتصل على الرقم +91 9526 360 000"')
    # numbers and phone numbers keep left-to-right order inside Arabic text
    s = s.replace(f">{PHONE}<", f'><bdi dir="ltr">{PHONE}</bdi><')
    s = s.replace(f"</small>{PHONE}</span>", f'</small><bdi dir="ltr">{PHONE}</bdi></span>')
    for n in ("+91 9847 111 378", "+91 8129 87 1761"):
        s = s.replace(f">{n}<", f'><bdi dir="ltr">{n}</bdi><')

    # internal site links go to the Arabic site
    s = s.replace('href="/en"', 'href="/ar"').replace('href="/en/', 'href="/ar/')
    s = s.replace('<a class="logo" href="index.html"', '<a class="logo" href="ar.html"').replace('<a class="footer-logo" href="index.html"', '<a class="footer-logo" href="ar.html"')
    s = re.sub(r'href="(about|doctors|gcc|stay|gallery|virtual-tour|blog|specialities|therapies|stories|faq|contact|privacy|refund|cancellation|pricing|terms)\.html"', r'href="\1-ar.html"', s)
    s = re.sub(r'href="treatment-([a-z0-9-]+)\.html"', r'href="treatment-\1-ar.html"', s)
    s = s.replace('href="book.html"', 'href="book-ar.html"').replace('href="treatments.html"', 'href="treatments-ar.html"')

    if missing:
        print("Missing English phrases (index.html changed?):", *missing, sep="\n  ")
        sys.exit(1)
    open(OUT, "w", encoding="utf-8").write(s)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
