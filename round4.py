# Round 4: content from the reference site for the homepage, About, Contact, Book, Gallery and FAQ.
# Every entry is (English, Arabic). Injected after the pages are built; safe to run more than once.
import html as H
import re

e = H.escape
ARROW = '<svg aria-hidden="true"><use href="#i-arrow"/></svg>'

UI = dict(
    more=("Read more", "اقرأ المزيد"), less=("Show less", "عرض أقل"),
    allq=("All questions", "كل الأسئلة"), go=("Learn more", "اعرف المزيد"),
)

CTA = dict(book=("Book a Consultation", "احجز استشارة"), wa=("WhatsApp us", "راسلنا على واتساب"))


def _cta(k, sfx):
    """A quiet two-button call to action placed under content sections."""
    return (f'<p class="sec-cta"><a class="btn btn--forest" href="book{sfx}.html">{CTA["book"][k]}</a>'
            f'<a class="btn btn--line" href="https://wa.me/919526360000" rel="noopener">{CTA["wa"][k]}</a></p>')


HOME_FAQ = dict(
    h=("Questions families ask", "أسئلة تطرحها العائلات"),
    p=("Milife Medicity is an Ayurveda and rehabilitation hospital in Kottakkal. Ayurveda, physiotherapy and natural therapies help restore function and keep you healthy.", "إجابات قصيرة عمّا تسأل عنه معظم العائلات أولًا."),
    items=[
        (("What is Milife Medicity?", "ما هو ماي لايف مدسيتي؟"),
         ("Milife Medicity is an Ayurveda and rehabilitation hospital in Kottakkal, Kerala, India. It combines Ayurveda, physiotherapy, yoga and other natural therapies with rehabilitation care.",
          "ماي لايف مدسيتي مستشفى للأيورفيدا والتأهيل في كوتاكال، كيرالا، الهند. يجمع بين الأيورفيدا والعلاج الطبيعي واليوغا وعلاجات طبيعية أخرى مع رعاية التأهيل.")),
        (("Where is Milife located?", "أين يقع ماي لايف؟"),
         ("The main campus is in Chenakkal, Kottakkal, Kerala 676510. There are also campuses in Perashannoor (Kuttippuram) and Puthur (Malappuram). The nearest airport is Calicut International (CCJ), about 28 km away.",
          "يقع الحرم الرئيسي في تشيناكال، كوتاكال، كيرالا 676510. وهناك أيضًا حرمان في بيراشانور (كوتيبورام) وبوتور (مالابورام). أقرب مطار هو مطار كاليكوت الدولي (CCJ)، على بُعد نحو 28 كم.")),
        (("What treatments does Milife offer?", "ما العلاجات التي يقدمها ماي لايف؟"),
         ("Ayurveda (including Panchakarma), physiotherapy, yoga, ozone therapy, halotherapy, chelation therapy, acupuncture, and Unani medicine and cupping therapy (Hijama), with rehabilitation for neurological, orthopaedic and paediatric conditions.",
          "الأيورفيدا (ومنها البانشاكارما)، والعلاج الطبيعي، واليوغا، والعلاج بالأوزون، والعلاج بالملح، والعلاج بالاستخلاب، والوخز بالإبر، والطب اليوناني مع الحجامة، إلى جانب التأهيل للحالات العصبية والعظمية وحالات الأطفال.")),
        (("Does Milife treat stroke and paralysis?", "هل يعالج ماي لايف الجلطة الدماغية والشلل؟"),
         ("Yes. Milife treats stroke, paralysis, Parkinson’s, multiple sclerosis, cerebral palsy, spine and joint conditions, and other neurological and orthopaedic disorders through coordinated rehabilitation and Ayurveda.",
          "نعم. يعالج ماي لايف الجلطة الدماغية والشلل ومرض باركنسون والتصلب المتعدد والشلل الدماغي وحالات العمود الفقري والمفاصل، وغيرها من الاضطرابات العصبية والعظمية، من خلال التأهيل والأيورفيدا ضمن خطة واحدة منسقة.")),
        (("How do international patients start treatment?", "كيف يبدأ المرضى من خارج الهند العلاج؟"),
         ("Send your medical report or a description of the illness. If a doctor advises admission, Milife’s tourism office can help with visa and tickets. Care is coordinated from arrival through stay for patients from the GCC and beyond.",
          "أرسل تقريرك الطبي أو وصفًا للحالة. وإذا نصح الطبيب بالدخول إلى المستشفى، يساعدك مكتب السفر في ماي لايف في التأشيرة والتذاكر. ونرتّب الرعاية من لحظة الوصول وطوال الإقامة للمرضى من دول الخليج وغيرها.")),
        (("How do I book a consultation?", "كيف أحجز استشارة؟"),
         ("Book online on this website, or contact the care desk by phone, WhatsApp or the contact form.",
          "احجز عبر هذا الموقع، أو تواصل مع مكتب الرعاية بالهاتف أو واتساب أو نموذج التواصل.")),
    ],
)

FAQ_EXTRA = [
    (("What I have to do if I plan to come to milife for treatment?", "ماذا أفعل إذا كنت أخطط للقدوم إلى ماي لايف للعلاج؟"),
     ("You need to send your medical report or to inform the details of illness. After that, if the doctor advises you to come to the hospital you should do so, on his advice.",
      "أرسل تقريرك الطبي أو أخبرنا بتفاصيل الحالة. وإذا نصحك الطبيب بعد ذلك بالحضور إلى المستشفى، فخطط لزيارتك وفق نصيحته.")),
] + HOME_FAQ["items"][2:4] + HOME_FAQ["items"][5:6]

ABOUT = dict(
    story=("Our story", "قصتنا"),
    p1=("Milife Medicity is located in the city of Kottakkal, Kerala, India. This city is famous for Ayurveda, the traditional Indian therapy for over a century. People from all over India and from all over the world come to Kottakkal for this treatment.",
        "يقع ماي لايف مدسيتي في كوتاكال، كيرالا، المدينة المشهورة بالأيورفيدا، العلاج الهندي التقليدي، منذ أكثر من قرن. ويأتي إليها الناس من كل أنحاء الهند ومن حول العالم لتلقي هذا العلاج."),
    rest=[
        ("Milife Medicity is a specialized hospital in Alternative Therapy offering you all types of treatments in Ayurveda, including all its branches and also offering Physiotherapy with modern facilities and advanced methods, as it offers Yoga, Ozone therapy, Halotherapy, Chelation therapy, Acupuncture, Unani medicine and Cupping therapy.",
         "ماي لايف مدسيتي مستشفى متخصص في العلاجات البديلة. نقدّم جميع أنواع العلاج بالأيورفيدا بكل فروعها، والعلاج الطبيعي بمرافق حديثة وأساليب متقدمة. كما نقدّم اليوغا، والعلاج بالأوزون، والعلاج بالملح، والعلاج بالاستخلاب، والوخز بالإبر، والطب اليوناني، والحجامة."),
        ("If the patient requests modern medicine along with alternative medicine due to his disease condition, we provide that also in Milife Medicity.",
         "وإذا كانت حالة المريض تستدعي الطب الحديث إلى جانب الطب البديل، فإننا نوفّره أيضًا في ماي لايف مدسيتي."),
        ("Our doctors and physicians provide medical care for visitors, with treatment facilities and amenities for patients and families.",
         "يقدّم أطباؤنا الرعاية الطبية للزوار، مع مرافق علاجية وخدمات تناسب المرضى وعائلاتهم."),
        ("Our ultimate goal is to provide complete health care and ample comfort for all our honorable brothers.",
         "هدفنا الأسمى أن نقدّم رعاية صحية متكاملة وراحة تامة لكل مريض وكل عائلة تأتي إلينا."),
    ],
    tag=("A Perfect Holistic Wellness clinic! Milife Medicity for Traditional Indian Therapy, Herbal treatment and Rehabilitation in advanced ways.",
         "عيادة متكاملة للعافية الشاملة: علاج هندي تقليدي، وعلاج بالأعشاب، وتأهيل بأساليب متقدمة."),
    offer=("Which treatments does Milife offer?", "ما العلاجات التي يقدمها ماي لايف؟"),
    feat=("Distinguishing Features Of Milife", "ما يميّز ماي لايف"),
    feat_p=("We provide all treatment facilities of the highest quality for our respected customers, and we also have high-quality amenities to honour them.", "نوفّر جميع المرافق العلاجية بأعلى جودة لعملائنا الكرام، كما نوفّر خدمات راقية تليق بهم."),
    offer_p=("In Milife, we provide all treatment facilities of the highest quality for our respected customers, and we also have high-quality amenities.",
             "نوفّر مرافق علاجية بأعلى جودة، مع خدمات راقية للمرضى وعائلاتهم."),
    cards=[
        ("physiotherapy", ("Physiotherapy", "العلاج الطبيعي"), ("Rehabilitation", "التأهيل"),
         ("Physiotherapy treats injuries, pain, muscle problems and illness of the body without medicines, using movement, exercise and manual techniques.",
          "يعالج الإصابات والألم ومشكلات العضلات وأمراض الجسم دون أدوية، بالحركة والتمارين والتقنيات اليدوية.")),
        ("yoga", ("Yoga", "اليوغا"), ("Mind & body", "العقل والجسد"),
         ("Yoga is a meditation and movement practice that originated in India centuries ago. It uses breathing exercises, postures and awareness to support recovery.",
          "ممارسة للتأمل والحركة نشأت في الهند. يدعم التنفس والوضعيات والوعي رحلة التعافي.")),
        ("ozone-therapy", ("Ozone therapy", "العلاج بالأوزون"), ("Integrative care", "رعاية تكاملية"),
         ("Ozone therapy is a form of alternative medicine that aims to increase oxygen in the body under clinical supervision.",
          "علاج بديل يهدف إلى زيادة الأكسجين في الجسم، ويُعطى تحت إشراف طبي.")),
        ("halotherapy", ("Halotherapy", "العلاج بالملح"), ("Salt therapy", "علاج بالملح"),
         ("Halotherapy is a drug-free natural treatment using micro particles of salt to support respiratory and skin conditions.",
          "علاج طبيعي دون أدوية يستخدم جزيئات دقيقة من الملح لدعم حالات الجهاز التنفسي والجلد.")),
        ("chelation-therapy", ("Chelation therapy", "العلاج بالاستخلاب"), ("Detox pathway", "مسار التخلص من السموم"),
         ("Chelation therapy is a medical process that involves administering a medicine called a chelator or chelating agent to remove heavy metals and minerals from the body.",
          "إجراء طبي يستخدم مادة مُستخلِبة لإزالة المعادن الثقيلة والأملاح المعدنية من الجسم.")),
        ("acupuncture", ("Acupuncture", "الوخز بالإبر"), ("Pain & balance", "الألم والتوازن"),
         ("Acupuncture is one of the key components of traditional Chinese medicine, and is commonly used to treat pain.",
          "من أهم مكونات الطب الصيني التقليدي، ويُستخدم عادةً لعلاج الألم.")),
        ("unani-hijama", ("Unani & cupping", "الطب اليوناني والحجامة"), ("Traditional care", "رعاية تقليدية"),
         ("Unani medicine is a traditional system that originated in ancient Greece. At Milife it is offered together with cupping therapy (Hijama).",
          "نظام علاجي تقليدي نشأ في اليونان القديمة، ويُقدَّم في ماي لايف مع الحجامة.")),
        ("ayurveda", ("Ayurveda", "الأيورفيدا"), ("Holistic medicine", "طب شامل"),
         ("Ayurveda is an ancient system of medicine that originated in the Indian subcontinent thousands of years ago, using herbs, diet and therapies such as Panchakarma.",
          "نظام طبي عريق من شبه القارة الهندية، يعتمد على الأعشاب والغذاء وعلاجات مثل البانشاكارما.")),
    ],
)

CONTACT = dict(
    h=("International patients", "المرضى من خارج الهند"),
    p=("Our international desk helps with medical visa guidance, airport transfers, and family accommodation. GCC & international: call · English & Arabic.",
       "يساعدك مكتبنا الدولي في إرشادات التأشيرة الطبية، والتنقل من المطار وإليه، وسكن العائلة. ونجيب على المكالمات بالعربية والإنجليزية."),
    cards=[
        (("A clinical team, not sales", "فريق طبي، لا مندوبو مبيعات"),
         ("Routed to physiatrists and senior care coordinators — never automated sales channels.",
          "تصل رسالتك إلى أطباء التأهيل وكبار منسّقي الرعاية، لا إلى قنوات مبيعات آلية.")),
        (("GCC & international desk", "مكتب الخليج والمرضى الدوليين"),
         ("Dedicated coordination for GCC & international patients, including remote report review.",
          "تنسيق مخصّص لمرضى الخليج والمرضى من الخارج، بما في ذلك مراجعة تقاريرك عن بُعد.")),
        (("Confidential", "سرية تامة"),
         ("Your health records and personal details are handled under strict confidentiality standards.",
          "نتعامل مع سجلاتك الصحية وبياناتك الشخصية وفق معايير صارمة للسرية.")),
    ],
    rest=[
        (("Airport & railway", "المطار ومحطة القطار"),
         ("Transfer coordination for domestic and international arrivals.", "تنسيق التنقل للقادمين من داخل الهند وخارجها.")),
        (("Accessibility", "سهولة الوصول"),
         ("Wheelchair-accessible campus with pickup available on request.", "حرم مهيّأ للكراسي المتحركة، مع خدمة التوصيل عند الطلب.")),
        (("A calm place to heal", "مكان هادئ للتعافي"),
         ("A peaceful environment designed for healing.", "بيئة هادئة صُممت من أجل التعافي.")),
    ],
    note=("Submitting does not commit you to admission. It lets our team review your case and offer initial guidance.",
          "تواصلك معنا لا يُلزمك بالدخول إلى المستشفى، بل يتيح لفريقنا مراجعة حالتك وتقديم إرشادات أولية."),
)

BOOK_NOTE = [
    ("Sending a request does not commit you to admission. It lets our team review your case and offer initial guidance.",
     "إرسال الطلب لا يُلزمك بالدخول إلى المستشفى، بل يتيح لفريقنا مراجعة حالتك وتقديم إرشادات أولية."),
    ("Your health records and personal details are handled under strict confidentiality standards.",
     "نتعامل مع سجلاتك الصحية وبياناتك الشخصية وفق معايير صارمة للسرية."),
]

GALLERY = dict(
    h=("A day of recovery", "يوم من التعافي"),
    p=("Architecture designed for recovery, spaces built for hope.",
       "عمارة صُممت للتعافي، ومساحات بُنيت للأمل."),
    steps=[
        (("Morning", "الصباح"), ("Panchakarma and Ayurvedic therapies open the day — easing the body and mind before physical rehabilitation begins.",
                                 "تبدأ اليوم علاجات البانشاكارما والأيورفيدا، فتريح الجسد والعقل قبل بدء التأهيل البدني.")),
        (("Midday", "منتصف النهار"), ("Supported treadmill sessions with real-time feedback, guided by a dedicated physiotherapist beside floor-to-ceiling garden views.",
                                      "جلسات مشي مدعومة على جهاز المشي مع متابعة فورية، بإشراف أخصائي علاج طبيعي، أمام إطلالات واسعة على الحديقة.")),
        (("Afternoon", "بعد الظهر"), ("Progress is reviewed by the full care team, so every next step in the recovery plan stays coordinated and clear.",
                                      "يراجع فريق الرعاية كاملًا التقدّم، لتبقى كل خطوة تالية في الخطة منسقة وواضحة.")),
        (("Evening", "المساء"), ("As sessions wind down, the courtyards and walkways settle into a calm, lantern-lit stillness — a quiet close to every day of recovery.",
                                 "ومع انتهاء الجلسات، تهدأ الساحات والممرات في سكينة تضيئها الفوانيس.")),
    ],
)


def _rm(k, inner):
    return (f'<details class="rm"><summary><span class="rm-more">{UI["more"][k]}</span>'
            f'<span class="rm-less">{UI["less"][k]}</span></summary><div class="rm-body">{inner}</div></details>')


def _q(k, q, a, n=None):
    num = f'<span class="q-n" dir="ltr">{n:02d}</span> ' if n else ""
    return (f'<details class="ip-q"><summary><span class="q-t">{num}{e(q[k])}</span><span class="ip-q-ic" aria-hidden="true"></span></summary>'
            f'<p>{e(a[k])}</p></details>')


def _put(path, marker, html, anchor, before=True):
    """Insert html wrapped in <!--marker--> comments at anchor (replacing any earlier copy)."""
    s = open(path, encoding="utf-8").read()
    s = re.sub(rf"<!--{marker}-->.*?<!--/{marker}-->", "", s, flags=re.S)
    if anchor not in s:
        print(f"round4: anchor missing in {path} ({marker})"); return
    block = f"<!--{marker}-->{html}<!--/{marker}-->"
    s = s.replace(anchor, block + anchor if before else anchor + block, 1)
    open(path, "w", encoding="utf-8").write(s)


def run(lang):
    k = 0 if lang == "en" else 1
    sfx = "" if lang == "en" else "-ar"
    home = "index.html" if lang == "en" else "ar.html"

    # Homepage: short FAQ before the final call to action
    f = HOME_FAQ
    qs = "".join(_q(k, q, a, i + 1) for i, (q, a) in enumerate(f["items"]))
    html = (f'<section class="band home-faq" id="faq" aria-labelledby="hfaq-title"><div class="wrap hf-grid">'
            f'<div class="hf-intro reveal"><h2 class="display" id="hfaq-title">{e(f["h"][k])}</h2><p>{e(f["p"][k])}</p>'
            f'<a class="link" href="faq{sfx}.html">{UI["allq"][k]}{ARROW}</a></div>'
            f'<div class="ip-faq hf-list reveal">{qs}</div></div></section>')
    _put(home, "r4-faq", html + "\n\n  ", "<!-- Final call to action")

    # FAQ page: extra questions from the reference
    extra = "".join(_q(k, q, a, 1 if i == 0 else None) for i, (q, a) in enumerate(FAQ_EXTRA))
    s = open(f"faq{sfx}.html", encoding="utf-8").read()
    i = s.find('<div class="ip-faq reveal">')
    if i > 0:
        _put(f"faq{sfx}.html", "r4-faq", extra, '<div class="ip-faq reveal">', before=False)

    # About: our story + what we offer
    a = ABOUT
    rest = "".join(f"<p>{e(p[k])}</p>" for p in a["rest"]) + f'<p class="ab-tag">{e(a["tag"][k])}</p>'
    cards = "".join(
        f'<li><a class="th-card" href="therapy-{slug}{sfx}.html"><small class="ab-kick">{e(kick[k])}</small>'
        f'<h3>{e(name[k])}</h3><p>{e(txt[k])}</p><span class="th-go">{UI["go"][k]}{ARROW}</span></a></li>'
        for slug, name, kick, txt in a["cards"])
    html = (f'<section class="ip-sec ab-story"><div class="wrap ab-story-in reveal"><h2 class="ip-h">{e(a["story"][k])}</h2>'
            f'<p class="ip-big">{e(a["p1"][k])}</p>{_rm(k, rest)}{_cta(k, sfx)}</div></section>\n'
            f'<section class="ip-sec ab-offer"><div class="wrap"><p class="ab-feat"><b>{e(a["feat"][k])}</b> {e(a["feat_p"][k])}</p><h2 class="ip-h">{e(a["offer"][k])}</h2>'
            f'<p class="ip-muted ab-offer-p">{e(a["offer_p"][k])}</p><ul class="ip-cards th-grid reveal">{cards}</ul>{_cta(k, sfx)}</div></section>\n')
    _put(f"about{sfx}.html", "r4-about", html, '<section class="band band--forest campuses ip-campuses">')

    # Contact: international desk
    c = CONTACT
    cards = "".join(f"<li><h3>{e(h[k])}</h3><p>{e(p[k])}</p></li>" for h, p in c["cards"])
    rest = ('<ul class="ip-cards ct-more">' + "".join(f"<li><h3>{e(h[k])}</h3><p>{e(p[k])}</p></li>" for h, p in c["rest"])
            + f'</ul><p class="ct-note">{e(c["note"][k])}</p>')
    html = (f'<div class="wrap ct-intl reveal"><h2 class="ip-h">{e(c["h"][k])}</h2><p class="ip-big">{e(c["p"][k])}</p>'
            f'<ul class="ip-cards ct-cards">{cards}</ul>{_rm(k, rest)}</div>\n    ')
    _put(f"contact{sfx}.html", "r4-contact", html, '<div class="wrap ip-visit reveal">')

    # Book: reassurance under "What happens next"
    html = '<ul class="bk-notes">' + "".join(f"<li>{e(n[k])}</li>" for n in BOOK_NOTE) + "</ul>"
    s = open(f"book{sfx}.html", encoding="utf-8").read()
    i = s.find('<div class="bk-next reveal">')
    j = s.find("</ol>", i)
    if i > 0 and j > 0:
        s = re.sub(r"<!--r4-book-->.*?<!--/r4-book-->", "", s, flags=re.S)
        j = s.find("</ol>", s.find('<div class="bk-next reveal">')) + 5
        s = s[:j] + f"<!--r4-book-->{html}<!--/r4-book-->" + s[j:]
        open(f"book{sfx}.html", "w", encoding="utf-8").write(s)

    # Gallery: a day of recovery, before the photo sections
    g = GALLERY
    steps = "".join(f'<li><span class="dt-ph-n" dir="ltr">{i + 1:02d}</span><h3>{e(h[k])}</h3><p>{e(p[k])}</p></li>'
                    for i, (h, p) in enumerate(g["steps"]))
    html = (f'<section class="ip-sec ga-day"><div class="wrap reveal"><h2 class="ip-h">{e(g["h"][k])}</h2>'
            f'<p class="ip-big">{e(g["p"][k])}</p><ol class="dt-phases">{steps}</ol>{_cta(k, sfx)}</div></section>\n')
    s = open(f"gallery{sfx}.html", encoding="utf-8").read()
    s = re.sub(r"<!--r4-gallery-->.*?<!--/r4-gallery-->", "", s, flags=re.S)
    i = s.find('<section class="ip-sec">')
    s = s[:i] + f"<!--r4-gallery-->{html}<!--/r4-gallery-->" + s[i:]
    open(f"gallery{sfx}.html", "w", encoding="utf-8").write(s)
    print(f"Round 4 ({lang}): home FAQ, FAQ, About, Contact, Book, Gallery")
