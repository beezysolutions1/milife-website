"""Content for the inner pages (English + Arabic). Lean on purpose: only what each page needs.

Source: Milife-Website-Content-GCC.pdf, trimmed. Block types are rendered by build_pages.inner_pages().
Each text is a (English, Arabic) pair.
"""

PAGES = [
    # ------------------------------------------------------------------ About
    dict(slug="about",
         nav=("About us", "من نحن"),
         title=("About Milife Medicity | Ayurveda Hospital in Kottakkal", "عن ماي لايف مدسيتي | مستشفى أيورفيدا في كوتاكال"),
         h1=("About Milife Medicity", "عن ماي لايف مدسيتي"),
         lede=("An Ayurveda and rehabilitation hospital in Kottakkal, Kerala. We bring Ayurveda, physiotherapy and modern medicine together, so every patient gets one complete plan.",
               "مستشفى للأيورفيدا والتأهيل في كوتاكال، كيرالا. نجمع الأيورفيدا والعلاج الطبيعي والطب الحديث معًا، ليحصل كل مريض على خطة واحدة متكاملة."),
         photo=("about-hero", ("The Milife Medicity campus in Kottakkal with its gardens", "حرم ماي لايف مدسيتي في كوتاكال وحدائقه")),
         blocks=[
             dict(type="stats", items=[("30,000+", ("patients cared for", "مريض تلقّوا رعايتنا")),
                                       ("400+", ("medical experts", "خبير طبي")),
                                       ("14", ("specialities", "تخصصًا طبيًا")),
                                       ("3", ("campuses in Kerala", "فروع في كيرالا"))]),
             dict(type="split", img=("about-courtyard", ("A Milife therapist caring for a smiling patient", "معالجة في ماي لايف تعتني بمريضة مبتسمة")), h=("Our promise", "وعدنا"),
                  p=("We treat every patient the way we would want our own mother, father or child to be treated: with patience, respect and honesty.",
                     "نعامل كل مريض كما نحب أن تُعامل أمهاتنا وآباؤنا وأطفالنا: بصبر واحترام وصدق.")),
             dict(type="cards", h=("Why families trust us", "لماذا تثق بنا العائلات"), items=[
                 (("One team, one plan", "فريق واحد، خطة واحدة"), ("Doctors, therapists and Ayurveda experts plan your care together.", "يخطط الأطباء والمعالجون وخبراء الأيورفيدا لرعايتك معًا.")),
                 (("A plan made for you", "خطة مصمّمة لك"), ("Based on your health, your history and your goals.", "مبنية على صحتك وتاريخك الطبي وأهدافك.")),
                 (("Modern tools", "أدوات حديثة"), ("Advanced diagnostics, robotic gait training and hydrotherapy.", "تشخيص متقدم، وتدريب المشي بالروبوت، والعلاج المائي.")),
                 (("Kerala's healing home", "موطن الشفاء في كيرالا"), ("Kottakkal has been known for Ayurveda for more than 100 years.", "تشتهر كوتاكال بالأيورفيدا منذ أكثر من 100 عام.")),
             ]),
             dict(type="campuses"),
         ],
         cta=(("Come and see why families travel to heal with us.", "تعال واكتشف لماذا تسافر العائلات إلينا للتعافي."), None)),

    # ------------------------------------------------------------------ Doctors
    dict(slug="doctors",
         nav=("Doctors", "الأطباء"),
         title=("Our Doctors | Milife Medicity, Kerala", "أطباؤنا | ماي لايف مدسيتي، كيرالا"),
         h1=("Our doctors", "أطباؤنا"),
         lede=("Senior doctors lead every plan, supported by 400+ medical experts across 14 specialities.",
               "يقود كبار الأطباء كل خطة علاج، بدعم أكثر من 400 خبير طبي في 14 تخصصًا."),
         blocks=[dict(type="doctors")],
         cta=(("Want to speak to a doctor first?", "تريد التحدث إلى طبيب أولًا؟"),
              ("Send your reports on WhatsApp. A doctor reviews them and replies honestly.", "أرسل تقاريرك عبر واتساب. يراجعها طبيب ويرد عليك بصدق."))),

    # ------------------------------------------------------------------ GCC patients
    dict(slug="gcc",
         nav=("GCC patients", "مرضى الخليج"),
         title=("For GCC Patients | Treatment in Kerala | Milife Medicity", "لمرضى الخليج | العلاج في كيرالا | ماي لايف مدسيتي"),
         h1=("Coming from the GCC", "قادم من دول الخليج"),
         lede=("From your first message to your trip home, our team handles the details, in Arabic or English.",
               "من رسالتك الأولى حتى عودتك إلى بلدك، يتولى فريقنا كل التفاصيل، بالعربية أو الإنجليزية."),
         photo=("gcc-guest", ("A Gulf guest enjoying a meal at the Milife Medicity restaurant", "ضيفة خليجية تستمتع بوجبتها في مطعم ماي لايف مدسيتي")),
         blocks=[
             dict(type="steps", h=("Your journey, step by step", "رحلتك خطوة بخطوة"), items=[
                 (("Send your report", "أرسل تقريرك"), ("Share reports or scans on WhatsApp.", "شارك التقارير أو صور الأشعة عبر واتساب.")),
                 (("A doctor reviews your case", "طبيب يراجع حالتك"), ("Honest advice, by message or video call.", "نصيحة صادقة، عبر الرسائل أو مكالمة فيديو.")),
                 (("We help with visa and tickets", "نساعدك في التأشيرة والتذاكر"), ("Our travel desk arranges the medical visa and flights.", "يرتّب مكتب السفر لدينا التأشيرة العلاجية والطيران.")),
                 (("We pick you up", "نستقبلك من المطار"), ("From Calicut International Airport (CCJ), about 28 km away.", "من مطار كاليكوت الدولي (CCJ)، على بُعد نحو 28 كم.")),
                 (("Your care begins", "تبدأ رعايتك"), ("One team, one plan, from day one.", "فريق واحد وخطة واحدة من اليوم الأول.")),
             ]),
             dict(type="checks", h=("Made for Gulf families", "مصمّم للعائلات الخليجية"), items=[
                 ("Arabic-speaking staff", "طاقم يتحدث العربية"),
                 ("Arabian restaurant with halal food", "مطعم عربي بطعام حلال"),
                 ("Mosque on campus", "مسجد داخل الحرم"),
                 ("Rooms, suites and villas for families", "غرف وأجنحة وفلل للعائلات"),
                 ("Money exchange, laundry and free Wi‑Fi", "صرافة وغسيل ملابس وإنترنت مجاني"),
             ]),
         ],
         cta=(("Don't wait and wonder. Ask a doctor today.", "لا تنتظر وتتساءل. اسأل طبيبًا اليوم."),
              ("Send the medical report on WhatsApp. We reply in Arabic or English.", "أرسل التقرير الطبي عبر واتساب. نرد عليك بالعربية أو الإنجليزية."))),

    # ------------------------------------------------------------------ Your stay
    dict(slug="stay",
         nav=("Your stay", "إقامتك"),
         title=("Your Stay | Rooms & Facilities | Milife Medicity", "إقامتك | الغرف والمرافق | ماي لايف مدسيتي"),
         h1=("Your stay", "إقامتك"),
         lede=("A green, calm campus in Kottakkal, with the comforts Gulf families care about most.",
               "حرم أخضر هادئ في كوتاكال، يضم وسائل الراحة التي تهتم بها العائلات الخليجية."),
         photo=("stay-room", ("A bright twin room with a balcony at Milife Medicity", "غرفة مزدوجة مشرقة مع شرفة في ماي لايف مدسيتي")),
         blocks=[
             dict(type="gallery", h=("A look around", "جولة في المكان"), items=[
                 ("stay-room2", ("Guest rooms", "غرف الضيوف")),
                 ("stay-lounge", ("Lounge", "الصالة")),
                 ("stay-dining", ("Restaurant with halal food", "مطعم بطعام حلال")),
                 ("stay-pool", ("Pool at dusk", "المسبح عند الغروب")),
                 ("stay-veranda", ("Morning coffee on the veranda", "قهوة الصباح في الشرفة")),
                 ("stay-walkway", ("Laterite walkway", "ممر من حجر اللاتيريت")),
             ]),
             dict(type="rooms", h=("Rooms", "الغرف"), items=[
                 (("Ruby Room", "غرفة روبي"), ("Air-conditioned room with bathroom, TV, fridge and kettle", "غرفة مكيّفة مع حمّام وتلفاز وثلاجة وغلاية"), ("2 people", "شخصان")),
                 (("Emerald Room", "غرفة إيميرالد"), ("Two rooms and a hall, TV and fridge", "غرفتان وصالة، تلفاز وثلاجة"), ("Families", "العائلات")),
                 (("Villa Platinum", "فيلا بلاتينوم"), ("Room and lounge, two beds, private kitchen", "غرفة وصالة، سريران، مطبخ خاص"), ("2 people", "شخصان")),
                 (("Diamond Suite Villa", "فيلا دايموند سويت"), ("Two rooms, a hall and a full private kitchen", "غرفتان وصالة ومطبخ خاص متكامل"), ("Families", "العائلات")),
             ]),
             dict(type="checks", h=("On campus", "داخل الحرم"), items=[
                 ("Mosque", "مسجد"),
                 ("Arabian restaurant with halal food", "مطعم عربي بطعام حلال"),
                 ("Children's play area and sports club", "منطقة ألعاب للأطفال ونادٍ رياضي"),
                 ("Laundry, money exchange and free Wi‑Fi", "غسيل ملابس وصرافة وإنترنت مجاني"),
                 ("Travel desk for visas, tickets and drivers", "مكتب سفر للتأشيرات والتذاكر والسائقين"),
             ]),
         ],
         cta=(("Want to see the rooms first?", "تريد رؤية الغرف أولًا؟"),
              ("Ask us on WhatsApp and we'll send photos and videos.", "اسألنا عبر واتساب وسنرسل لك الصور والفيديو."))),

    # ------------------------------------------------------------------ Specialities
    dict(slug="specialities",
         nav=("Specialities", "التخصصات"),
         title=("14 Medical Specialities | Milife Medicity, Kerala", "14 تخصصًا طبيًا | ماي لايف مدسيتي، كيرالا"),
         h1=("14 specialities, one team", "14 تخصصًا، فريق واحد"),
         lede=("No running from clinic to clinic. Every part of your health is looked after in one place.",
               "لا حاجة للتنقل بين العيادات. نعتني بكل جوانب صحتك في مكان واحد."),
         photo=("sp-hero", ("The rehabilitation gym at Milife Medicity", "صالة التأهيل في ماي لايف مدسيتي")),
         blocks=[
             dict(type="cards", h=("Where most journeys begin", "من هنا تبدأ معظم الرحلات"), items=[
                 (("Neurology & Stroke Rehabilitation", "الأعصاب وتأهيل الجلطات"), ("Stroke, brain injury and Parkinson's care.", "رعاية الجلطة وإصابات الدماغ وباركنسون."), "sp-neuro"),
                 (("Orthopaedics & Sports Rehabilitation", "العظام والتأهيل الرياضي"), ("Joints, spine, sports injuries and recovery after surgery.", "المفاصل والعمود الفقري والإصابات الرياضية والتعافي بعد الجراحة."), "sp-ortho"),
                 (("Paediatrics & Child Development", "طب الأطفال ونموّهم"), ("Cerebral palsy, autism and developmental delay.", "الشلل الدماغي والتوحد وتأخر النمو."), "sp-child"),
             ]),
             dict(type="tags", h=("All our specialities", "جميع تخصصاتنا"), items=[
                 ("Rheumatology", "الروماتيزم"), ("Cardio & Respiratory", "القلب والجهاز التنفسي"), ("Gastroenterology & Hepatology", "الجهاز الهضمي والكبد"),
                 ("Nephrology & Urology", "الكلى والمسالك البولية"), ("Women's Health", "صحة المرأة"), ("Sexual Medicine & Fertility", "الطب الجنسي والخصوبة"),
                 ("Dental Care", "طب الأسنان"), ("Eye & ENT", "العيون والأنف والأذن والحنجرة"), ("Psychiatry & Behavioural Health", "الطب النفسي والسلوكي"),
                 ("Dermatology", "الجلدية"), ("Geriatric Care", "رعاية كبار السن"),
             ]),
         ],
         cta=(("Not sure which speciality you need?", "لست متأكدًا من التخصص الذي تحتاجه؟"),
              ("Tell us what you are feeling. We'll connect you with the right doctor.", "أخبرنا بما تشعر به، وسنوصلك بالطبيب المناسب."))),

    # ------------------------------------------------------------------ Patient stories
    dict(slug="stories",
         nav=("Patient stories", "قصص المرضى"),
         title=("Patient Stories | Google Reviews | Milife Medicity", "قصص المرضى | مراجعات Google | ماي لايف مدسيتي"),
         h1=("Patient stories", "قصص المرضى"),
         lede=("Real words from real families, from Google.", "كلمات حقيقية من عائلات حقيقية، من Google."),
         blocks=[dict(type="reviews")],
         cta=(("Your family's story could be next.", "قد تكون قصة عائلتك التالية."), None)),

    # ------------------------------------------------------------------ FAQ
    dict(slug="faq",
         nav=("FAQ", "الأسئلة الشائعة"),
         title=("FAQ | Questions Gulf Families Ask | Milife Medicity", "الأسئلة الشائعة | ماي لايف مدسيتي"),
         h1=("Frequently Asked Questions", "الأسئلة الشائعة"),
         lede=("Short, honest answers. Still unsure? Message us.", "إجابات قصيرة وصادقة. ما زلت مترددًا؟ راسلنا."),
         blocks=[dict(type="faq", items=[
             (("Where is Milife Medicity?", "أين تقع ماي لايف مدسيتي؟"),
              ("Our main campus is in Chenakkal, Kottakkal, Kerala. Calicut International Airport (CCJ) is about 28 km away.",
               "يقع حرمنا الرئيسي في تشيناكال، كوتاكال، كيرالا. ويبعد مطار كاليكوت الدولي (CCJ) نحو 28 كم.")),
             (("Can you help my father after his stroke?", "هل يمكنكم مساعدة والدي بعد الجلطة؟"),
              ("In many cases, yes. Send his report on WhatsApp and our doctor will tell you honestly what is possible.",
               "في كثير من الحالات نعم. أرسل تقريره عبر واتساب وسيخبرك طبيبنا بصدق بما هو ممكن.")),
             (("Do you treat children?", "هل تعالجون الأطفال؟"),
              ("Yes. We have gentle, family-centred programmes for cerebral palsy, autism and developmental delay.",
               "نعم. لدينا برامج لطيفة تتمحور حول العائلة للشلل الدماغي والتوحد وتأخر النمو.")),
             (("Can I talk to a doctor before I travel?", "هل يمكنني التحدث مع طبيب قبل السفر؟"),
              ("Yes, by video call. Some conditions need an in-person check; we will tell you clearly.",
               "نعم، عبر مكالمة فيديو. بعض الحالات تحتاج فحصًا حضوريًا، وسنخبرك بذلك بوضوح.")),
             (("Will someone speak Arabic?", "هل يوجد من يتحدث العربية؟"),
              ("Yes. Arabic-speaking staff help you before you arrive and throughout your stay.",
               "نعم. يساعدك طاقم يتحدث العربية قبل وصولك وطوال إقامتك.")),
             (("Is the food halal? Is there a place to pray?", "هل الطعام حلال؟ وهل يوجد مكان للصلاة؟"),
              ("Yes. We have an Arabian restaurant with halal food and a mosque on campus.",
               "نعم. لدينا مطعم عربي بطعام حلال ومسجد داخل الحرم.")),
             (("Can my family stay with me?", "هل يمكن لعائلتي الإقامة معي؟"),
              ("Yes. We have rooms for two, and suites and villas with private kitchens for families.",
               "نعم. لدينا غرف لشخصين، وأجنحة وفلل بمطابخ خاصة للعائلات.")),
             (("Do you help with the visa and travel?", "هل تساعدون في التأشيرة والسفر؟"),
              ("Yes. Our travel desk helps with the medical visa and tickets, and our driver meets you at the airport.",
               "نعم. يساعدك مكتب السفر في التأشيرة العلاجية والتذاكر، ويستقبلك سائقنا في المطار.")),
             (("How long will treatment take?", "كم تستغرق مدة العلاج؟"),
              ("It depends on the condition. Our doctor gives you a clear plan after the first check-up.",
               "يعتمد ذلك على الحالة. يقدّم لك طبيبنا خطة واضحة بعد الفحص الأول.")),
             (("Is Ayurvedic treatment safe?", "هل علاج الأيورفيدا آمن؟"),
              ("When given by qualified doctors, it is generally safe. A doctor checks every patient first.",
               "عندما يقدّمه أطباء مؤهلون، يكون آمنًا بشكل عام. ويفحص الطبيب كل مريض أولًا.")),
         ])],
         cta=(("Still have a question?", "ما زال لديك سؤال؟"), ("Ask us. A real person will answer.", "اسألنا، وسيرد عليك شخص حقيقي."))),

    # ------------------------------------------------------------------ Contact
    dict(slug="contact",
         nav=("Contact", "تواصل معنا"),
         title=("Contact Milife Medicity | Kottakkal, Kerala", "تواصل مع ماي لايف مدسيتي | كوتاكال، كيرالا"),
         h1=("Talk to us", "تحدث معنا"),
         lede=("Just tell us what is happening. A real person replies, in Arabic or English.",
               "أخبرنا فقط بما يحدث. سيرد عليك شخص حقيقي بالعربية أو الإنجليزية."),
         blocks=[dict(type="contact")],
         cta=None),
]

CONTACT = dict(
    hours=("Inquiry hours 08:00 – 20:00 IST · Desk open (6:30 am to 6:30 pm in Riyadh, 7:30 am to 7:30 pm in Dubai).",
           "ساعات الاستفسار 08:00 – 20:00 بتوقيت الهند · المكتب مفتوح (6:30 صباحًا حتى 6:30 مساءً بتوقيت الرياض، و7:30 صباحًا حتى 7:30 مساءً بتوقيت دبي)."),
    wa=("WhatsApp (fastest)", "واتساب (الأسرع)"), call=("Call us", "اتصل بنا"), email=("Admissions email", "بريد القبول"),
    visit=("Visit us", "زورونا"), airport=("About 28 km from Calicut International Airport (CCJ)", "على بُعد نحو 28 كم من مطار كاليكوت الدولي (CCJ)"),
    addr=("Chenakkal, Nayadipara Road, Kottakkal, Kerala 676510, India", "تشيناكال، طريق نايادي بارا، كوتاكال، كيرالا 676510، الهند"),
    map=("Open in Google Maps", "افتح في خرائط Google"),
)

LBL = {
    "en": dict(home="Home", book="Book a Consultation", wa="WhatsApp Us", rating="Google rating", review="Google review",
               role="", campuses="Our campuses", main="Main campus", room="Room", inside="What's inside", good="Good for"),
    "ar": dict(home="الرئيسية", book="احجز استشارة", wa="راسلنا على واتساب", rating="تقييم Google", review="مراجعة Google · مترجمة",
               role="", campuses="فروعنا", main="الفرع الرئيسي", room="الغرفة", inside="المحتويات", good="مناسبة لـ"),
}

# ------------------------------------------------------------------ Therapies (added to match milife.adnora.in)
PAGES.insert(2, dict(slug="therapies",
     nav=("Therapies", "العلاجات المساندة"),
     title=("Therapies: Ayurveda, Physiotherapy & More | Milife Medicity", "العلاجات: الأيورفيدا والعلاج الطبيعي وغيرها | ماي لايف مدسيتي"),
     h1=("Therapies under one roof", "علاجات تحت سقف واحد"),
     lede=("Ayurveda, physiotherapy and natural therapies in one place. Every therapy starts with a doctor's check-up.",
           "الأيورفيدا والعلاج الطبيعي والعلاجات الطبيعية في مكان واحد. يبدأ كل علاج بفحص الطبيب."),
     blocks=[
         dict(type="cards", h=("Main therapies", "العلاجات الرئيسية"), items=[
             (("Ayurveda", "الأيورفيدا"), ("Kerala's natural medicine: herbs, warm oils, food and gentle treatments.", "طب كيرالا الطبيعي: أعشاب وزيوت دافئة وغذاء وعلاجات لطيفة.")),
             (("Physiotherapy", "العلاج الطبيعي"), ("Exercise and hands-on care to move better, without medicines.", "تمارين وعلاج يدوي لحركة أفضل، دون أدوية.")),
             (("Yoga", "اليوغا"), ("Breathing and gentle postures to calm the mind and strengthen the body.", "تنفّس ووضعيات لطيفة لتهدئة العقل وتقوية الجسم.")),
             (("Unani Medicine & Cupping Therapy", "الطب اليوناني والحجامة"), ("Traditional Unani medicine and cupping, familiar to many Gulf families.", "الطب اليوناني التقليدي والحجامة، المألوفان لدى كثير من العائلات الخليجية.")),
             (("Acupuncture", "الوخز بالإبر"), ("Very thin needles on chosen points, often used for pain.", "إبر رفيعة جدًا على نقاط محددة، تُستخدم غالبًا للألم.")),
             (("Ozone Therapy", "العلاج بالأوزون"), ("A supervised therapy that aims to raise oxygen in the body.", "علاج تحت إشراف طبي يهدف إلى زيادة الأكسجين في الجسم.")),
             (("Halotherapy", "العلاج بالملح"), ("Relaxing in a salt room to support breathing and skin.", "الاسترخاء في غرفة ملح لدعم التنفس والبشرة.")),
             (("Chelation Therapy", "العلاج بالاستخلاب"), ("A medical treatment that helps the body remove heavy metals.", "علاج طبي يساعد الجسم على التخلص من المعادن الثقيلة.")),
         ]),
         dict(type="photostrip", h=("Ayurveda at Milife", "الأيورفيدا في ماي لايف"),
              items=["ay-1", "ay-2", "ay-3", "ay-4", "ay-5", "ay-6", "ay-7", "ay-8"],
              alt=("Ayurveda therapy at Milife Medicity, Kottakkal", "علاج أيورفيدي في ماي لايف مدسيتي، كوتاكال")),
         dict(type="mini", h=("Ayurveda therapies", "العلاجات الأيورفيدية"), items=[
             (("Panchakarma", "البانشاكارما"), ("Five gentle treatments that cleanse and reset the body.", "خمسة علاجات لطيفة تنقّي الجسم وتجدّده.")),
             (("Abhyanga", "أبهيانغا"), ("Full-body massage with warm herbal oil.", "تدليك كامل للجسم بزيت عشبي دافئ.")),
             (("Shirodhara", "شيرودارا"), ("A slow stream of warm oil on the forehead to calm the mind.", "تيار بطيء من الزيت الدافئ على الجبهة لتهدئة العقل.")),
             (("Njavarakizhi", "نجافاراكيزي"), ("Massage with warm bundles of herbal rice for joints and muscles.", "تدليك بصُرر دافئة من الأرز العشبي للمفاصل والعضلات.")),
             (("Pizhichil", "بيزيتشيل"), ("Warm herbal oil poured over the body with gentle massage.", "زيت عشبي دافئ يُسكب على الجسم مع تدليك لطيف.")),
             (("Kativasthi", "كاتيفاستي"), ("Warm oil held on the lower back for back pain.", "زيت دافئ يُحفظ على أسفل الظهر لآلام الظهر.")),
             (("Marma therapy", "علاج المارما"), ("Gentle pressure on special points of the body.", "ضغط لطيف على نقاط خاصة في الجسم.")),
             (("Nasya", "ناسيا"), ("Herbal oils given through the nose for the head and sinuses.", "زيوت عشبية عبر الأنف للرأس والجيوب الأنفية.")),
             (("Udvarthanam", "أودفارثانام"), ("Firm massage with dry herbal powder.", "تدليك قوي بمسحوق عشبي جاف.")),
             (("Ushma Sweda", "أوشما سويدا"), ("A herbal steam bath after oil massage.", "حمام بخار عشبي بعد التدليك بالزيت.")),
             (("Sarvanga Takra Dhara", "سارفانغا تاكرا دارا"), ("Medicated buttermilk poured over the body.", "لبن مخيض طبي يُسكب على الجسم.")),
             (("Shirovasti", "شيروفاستي"), ("Warm herbal oil held on the head inside a cap.", "زيت عشبي دافئ يُحفظ على الرأس داخل قبعة.")),
             (("Tarpana", "تاربانا"), ("Warm medicated ghee held over tired eyes.", "سمن طبي دافئ يُحفظ فوق العينين المتعبتين.")),
             (("Bidalaka", "بيدالاكا"), ("A herbal paste on the closed eyelids.", "معجون عشبي على الجفون المغلقة.")),
             (("Agnikarma", "أغنيكارما"), ("Short, controlled heat on a painful spot.", "حرارة قصيرة ومضبوطة على موضع الألم.")),
             (("Raktamoksha", "راكتاموكشا"), ("Removing a small amount of blood, sometimes with leeches.", "إزالة كمية صغيرة من الدم، أحيانًا بالعلق.")),
             (("Snehapana", "سنيهابانا"), ("Measured doses of medicated ghee before cleansing.", "جرعات محسوبة من السمن الطبي قبل التنقية.")),
             (("Vamana", "فامانا"), ("A guided cleansing that clears the chest and stomach.", "تنقية موجّهة للصدر والمعدة.")),
             (("Virechana", "فيريتشانا"), ("Herbal medicines that gently cleanse the gut.", "أدوية عشبية تنقّي الأمعاء بلطف.")),
             (("Vasti", "فاستي"), ("Herbal oils and medicines given as an enema.", "زيوت وأدوية عشبية تُعطى كحقنة شرجية.")),
             (("Uttara Vasti", "أوتارا فاستي"), ("A special Vasti for urinary and reproductive health.", "نوع خاص من الفاستي لصحة الجهاز البولي والتناسلي.")),
         ]),
     ],
     cta=(("Not sure which therapy you need?", "لست متأكدًا من العلاج الذي تحتاجه؟"),
          ("Tell us the problem. Our doctor will suggest the right plan.", "أخبرنا بالمشكلة، وسيقترح طبيبنا الخطة المناسبة."))))

# ------------------------------------------------------------------ Gallery
def _g(sm, lg, en, ar):
    return (sm, lg, (en, ar))
PAGES.insert(PAGES.index(next(p for p in PAGES if p["slug"] == "stories")), dict(slug="gallery",
     nav=("Gallery", "معرض الصور"),
     title=("Gallery | Inside Milife Medicity, Kottakkal", "معرض الصور | داخل ماي لايف مدسيتي، كوتاكال"),
     h1=("See where healing happens", "شاهد أين يبدأ التعافي"),
     lede=("Real photos of our campus, rooms, therapy halls and Ayurveda suites in Kottakkal, Kerala.",
           "صور حقيقية لحرمنا وغرفنا وقاعات العلاج وأجنحة الأيورفيدا في كوتاكال، كيرالا."),
     blocks=[
         dict(type="lightbox", h=("Campus", "الحرم"), items=[
             _g("campus-kottakkal-800", "campus-kottakkal-1800", "Kottakkal main campus at sunrise", "الحرم الرئيسي في كوتاكال عند الشروق"),
             _g("about-hero-700", "about-hero-1300", "Gardens around the main building", "الحدائق حول المبنى الرئيسي"),
             _g("stay-walkway-700", "stay-walkway-1300", "Laterite walkway", "ممر من حجر اللاتيريت"),
             _g("stay-pool-700", "stay-pool-1300", "Pool at dusk", "المسبح عند الغروب"),
             _g("campus-perashannoor-real-600", "campus-perashannoor-real-1000", "Perashannoor campus", "حرم بيراشانور"),
             _g("campus-puthur-real-600", "campus-puthur-real-1000", "Puthur campus", "حرم بوتور"),
         ]),
         dict(type="lightbox", h=("Rooms & dining", "الغرف والمطعم"), items=[
             _g("stay-room-700", "stay-room-1300", "Twin room with balcony", "غرفة مزدوجة مع شرفة"),
             _g("stay-room2-700", "stay-room2-1300", "Guest room", "غرفة الضيوف"),
             _g("stay-lounge-700", "stay-lounge-1300", "Lounge", "الصالة"),
             _g("gcc-guest-700", "gcc-guest-1300", "Restaurant with halal food", "مطعم بطعام حلال"),
             _g("stay-dining-700", "stay-dining-1300", "Tea is served", "تقديم الشاي"),
             _g("stay-veranda-700", "stay-veranda-1300", "Morning coffee on the veranda", "قهوة الصباح في الشرفة"),
         ]),
         dict(type="lightbox", h=("Therapy", "العلاج"), items=[
             _g("sp-hero-700", "sp-hero-1300", "Rehabilitation gym", "صالة التأهيل"),
             _g("tx-stroke-recovery-700", "tx-stroke-recovery-1300", "Robotic hand therapy", "علاج اليد بالروبوت"),
             _g("tx-spinal-cord-injury-rehabilitation-700", "tx-spinal-cord-injury-rehabilitation-1300", "Gait training", "تدريب المشي"),
             _g("tx-cerebral-palsy-rehabilitation-700", "tx-cerebral-palsy-rehabilitation-1300", "Child therapy", "علاج الأطفال"),
             _g("tx-multiple-sclerosis-rehabilitation-700", "tx-multiple-sclerosis-rehabilitation-1300", "Exercise therapy", "العلاج بالتمارين"),
             _g("tx-parkinsons-rehabilitation-700", "tx-parkinsons-rehabilitation-1300", "Walking practice in the garden", "تمرين المشي في الحديقة"),
         ]),
         dict(type="lightbox", h=("Ayurveda", "الأيورفيدا"), items=[
             _g("ay-1-600", "ay-1-1000", "Abhyanga massage", "تدليك أبهيانغا"),
             _g("ay-6-600", "ay-6-1000", "Shirodhara", "شيرودارا"),
             _g("ay-3-600", "ay-3-1000", "Shirovasti", "شيروفاستي"),
             _g("ay-2-600", "ay-2-1000", "Ayurveda preparation", "تحضيرات الأيورفيدا"),
             _g("ay-5-600", "ay-5-1000", "Herbal bundles and oils", "صُرر الأعشاب والزيوت"),
             _g("ay-7-600", "ay-7-1000", "Ayurveda suite", "جناح الأيورفيدا"),
         ]),
     ],
     cta=(("Want a video tour before you decide?", "تريد جولة بالفيديو قبل أن تقرر؟"),
          ("Ask us on WhatsApp and we'll send one today.", "اسألنا عبر واتساب وسنرسلها لك اليوم."))))

# ------------------------------------------------------------------ 360° virtual tour (client requirement)
PAGES.insert(PAGES.index(next(p for p in PAGES if p["slug"] == "gallery")) + 1, dict(slug="virtual-tour",
     nav=("360° Virtual Tour", "جولة افتراضية 360°"),
     title=("360° Virtual Tour | Walk Through Milife Medicity, Kottakkal, Chinakkal & Valanchery", "جولة افتراضية 360° | تجوّل في ماي لايف مدسيتي، كوتاكال وتشيناكال وفالانشيري"),
     h1=("Walk through Milife in 360°", "تجوّل في ماي\u00a0لايف بزاوية 360°"),
     lede=("Look around our Kottakkal, Chinakkal and Valanchery campuses, therapy halls, rooms and villas before you travel. Drag to look in any direction, or move your phone.",
           "شاهد حُرُمنا في كوتاكال وتشيناكال وفالانشيري، وقاعات العلاج والغرف والفلل قبل أن تسافر. اسحب للنظر في أي اتجاه، أو حرّك هاتفك."),
     short=("Step inside our Kottakkal, Chinakkal and Valanchery campuses before you travel.",
            "ادخل إلى حُرُمنا في كوتاكال وتشيناكال وفالانشيري قبل أن تسافر."),
     immersive=True,
     blocks=[dict(type="tour360")],
     cta=(("Like what you see?", "هل أعجبك ما رأيت؟"),
          ("Tell us about the patient. We'll suggest a plan and the right room.", "أخبرنا عن المريض، وسنقترح خطة العلاج والغرفة المناسبة."))))
GALLERY_TOUR = dict(type="tourteaser")
next(p for p in PAGES if p["slug"] == "gallery")["blocks"].insert(0, GALLERY_TOUR)
