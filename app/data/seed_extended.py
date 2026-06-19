import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.database.db import SessionLocal, engine
from app.models.models import Base, Category, Word

def seed_extended():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # Clear existing data
    db.query(Word).delete()
    db.query(Category).delete()
    db.commit()

    categories = [
        Category(name_en="Daily Life",    name_ar="الحياة اليومية", name_bn="দৈনন্দিন জীবন", icon="sun",      level=1),
        Category(name_en="Family",        name_ar="العائلة",        name_bn="পরিবার",          icon="users",    level=1),
        Category(name_en="Education",     name_ar="التعليم",        name_bn="শিক্ষা",           icon="book",     level=1),
        Category(name_en="Food & Drink",  name_ar="الطعام والشراب", name_bn="খাবার ও পানীয়",   icon="salad",    level=1),
        Category(name_en="Religion",      name_ar="الدين",          name_bn="ধর্ম",             icon="heart",    level=1),
        Category(name_en="Nature",        name_ar="الطبيعة",        name_bn="প্রকৃতি",           icon="tree",     level=1),
        Category(name_en="Human Body",    name_ar="جسم الإنسان",    name_bn="মানবদেহ",          icon="heart",    level=2),
        Category(name_en="Colors",        name_ar="الألوان",        name_bn="রঙ",               icon="palette",  level=1),
        Category(name_en="Numbers",       name_ar="الأرقام",        name_bn="সংখ্যা",            icon="hash",     level=1),
        Category(name_en="Travel",        name_ar="السفر",          name_bn="ভ্রমণ",             icon="plane",    level=2),
        Category(name_en="Emotions",      name_ar="المشاعر",        name_bn="আবেগ",             icon="smile",    level=2),
        Category(name_en="Time & Days",   name_ar="الوقت والأيام",  name_bn="সময় ও দিন",        icon="clock",    level=1),
    ]

    for c in categories:
        db.add(c)
    db.flush()

    def w(cat_idx, en, ar, ar_r, bn, bn_r, ph, ex_en, ex_ar, ex_bn, level=1):
        return Word(
            category_id=categories[cat_idx].id,
            english=en, arabic=ar, arabic_romanized=ar_r,
            bangla=bn, bangla_romanized=bn_r, phonetic_en=ph,
            example_en=ex_en, example_ar=ex_ar, example_bn=ex_bn, level=level
        )

    words = [
        # ── DAILY LIFE (0) ──────────────────────────────────────
        w(0,"Water",    "ماء",      "māʾ",       "পানি",    "Pāni",    "/ ˈwɔːtər /", "Drink water daily.",          "اشرب الماء يومياً.",         "প্রতিদিন পানি পান করুন।"),
        w(0,"House",    "بيت",      "bayt",      "বাড়ি",   "Bāṛi",   "/ haʊs /",    "This is my house.",           "هذا بيتي.",                  "এটি আমার বাড়ি।"),
        w(0,"Morning",  "صباح",     "ṣabāḥ",    "সকাল",   "Sakāl",  "/ ˈmɔːrnɪŋ /","Good morning!",               "صباح الخير!",                "শুভ সকাল!"),
        w(0,"Evening",  "مساء",     "masāʾ",    "সন্ধ্যা", "Sandhyā","/ ˈiːvnɪŋ /", "Good evening!",               "مساء الخير!",                "শুভ সন্ধ্যা!"),
        w(0,"Night",    "ليل",      "layl",      "রাত",    "Rāt",    "/ naɪt /",    "Good night!",                 "تصبح على خير!",              "শুভ রাত্রি!"),
        w(0,"Work",     "عمل",      "ʿamal",    "কাজ",    "Kāj",    "/ wɜːrk /",   "Hard work pays off.",         "العمل الجاد يؤتي ثماره.",    "কঠোর পরিশ্রম ফল দেয়।"),
        w(0,"Time",     "وقت",      "waqt",      "সময়",   "Samay",  "/ taɪm /",    "Time is precious.",           "الوقت ثمين.",                "সময় মূল্যবান।"),
        w(0,"Money",    "مال",      "māl",       "টাকা",   "Ṭākā",   "/ ˈmʌni /",   "I need money.",               "أحتاج إلى المال.",           "আমার টাকা দরকার।"),
        w(0,"Door",     "باب",      "bāb",       "দরজা",   "Darjā",  "/ dɔːr /",    "Please close the door.",      "من فضلك أغلق الباب.",        "দরজাটি বন্ধ করুন।"),
        w(0,"Road",     "طريق",     "ṭarīq",    "রাস্তা",  "Rāstā",  "/ roʊd /",    "The road is long.",           "الطريق طويل.",               "রাস্তাটি দীর্ঘ।"),
        w(0,"Market",   "سوق",      "sūq",       "বাজার",  "Bājār",  "/ ˈmɑːrkɪt /","Let us go to the market.",    "لنذهب إلى السوق.",           "চলুন বাজারে যাই।"),
        w(0,"Sleep",    "نوم",      "nawm",      "ঘুম",    "Ghum",   "/ sliːp /",   "I need to sleep.",            "أحتاج إلى النوم.",           "আমার ঘুমাতে হবে।"),
        w(0,"Bath",     "حمام",     "ḥammām",   "গোসল",   "Gosal",  "/ bæθ /",     "Take a bath daily.",          "استحم يومياً.",              "প্রতিদিন গোসল করুন।"),
        w(0,"Clothes",  "ملابس",    "malābis",  "পোশাক",  "Poshāk", "/ kloʊðz /",  "Wear clean clothes.",         "ارتدِ ملابس نظيفة.",         "পরিষ্কার পোশাক পরুন।"),
        w(0,"Phone",    "هاتف",     "hātif",    "ফোন",    "Phon",   "/ foʊn /",    "My phone is new.",            "هاتفي جديد.",                "আমার ফোন নতুন।"),

        # ── FAMILY (1) ──────────────────────────────────────────
        w(1,"Mother",   "أم",       "ʾumm",     "মা",     "Mā",     "/ ˈmʌðər /",  "My mother is kind.",          "أمي طيبة.",                  "আমার মা দয়ালু।"),
        w(1,"Father",   "أب",       "ʾab",      "বাবা",   "Bābā",   "/ ˈfɑːðər /", "My father works hard.",       "أبي يعمل بجد.",              "আমার বাবা পরিশ্রম করেন।"),
        w(1,"Brother",  "أخ",       "ʾakh",     "ভাই",    "Bhāi",   "/ ˈbrʌðər /", "I have one brother.",         "لدي أخ واحد.",               "আমার একজন ভাই আছে।"),
        w(1,"Sister",   "أخت",      "ʾukht",    "বোন",    "Bon",    "/ ˈsɪstər /", "My sister is smart.",         "أختي ذكية.",                 "আমার বোন বুদ্ধিমান।"),
        w(1,"Son",      "ابن",      "ibn",      "ছেলে",   "Chele",  "/ sʌn /",     "He is my son.",               "هو ابني.",                   "সে আমার ছেলে।"),
        w(1,"Daughter", "بنت",      "bint",     "মেয়ে",   "Meye",   "/ ˈdɔːtər /", "She is my daughter.",         "هي بنتي.",                   "সে আমার মেয়ে।"),
        w(1,"Family",   "عائلة",    "ʿāʾila",  "পরিবার", "Paribār","/ ˈfæmɪli /", "Family is everything.",       "العائلة هي كل شيء.",         "পরিবারই সব কিছু।"),
        w(1,"Husband",  "زوج",      "zawj",     "স্বামী",  "Swāmi",  "/ ˈhʌzbənd /","He is a good husband.",       "هو زوج طيب.",                "সে একজন ভালো স্বামী।"),
        w(1,"Wife",     "زوجة",     "zawja",    "স্ত্রী",  "Stri",   "/ waɪf /",    "She is my wife.",             "هي زوجتي.",                  "সে আমার স্ত্রী।"),
        w(1,"Child",    "طفل",      "ṭifl",    "শিশু",   "Shishu", "/ tʃaɪld /",  "The child is happy.",         "الطفل سعيد.",                "শিশুটি সুখী।"),
        w(1,"Grandfather","جد",     "jadd",     "দাদা",   "Dādā",   "/ ˈɡrænfɑːðər /","My grandfather is old.",   "جدي كبير في السن.",          "আমার দাদা বৃদ্ধ।"),
        w(1,"Grandmother","جدة",    "jadda",    "দাদি",   "Dādi",   "/ ˈɡrænmʌðər /","My grandmother is wise.",   "جدتي حكيمة.",                "আমার দাদি জ্ঞানী।"),

        # ── EDUCATION (2) ───────────────────────────────────────
        w(2,"Book",     "كتاب",     "kitāb",    "বই",     "Boi",    "/ bʊk /",     "Read the book.",              "اقرأ الكتاب.",               "বইটি পড়ুন।"),
        w(2,"School",   "مدرسة",    "madrasa",  "স্কুল",  "Skul",   "/ skuːl /",   "Go to school daily.",         "اذهب إلى المدرسة يومياً.",   "প্রতিদিন স্কুলে যাও।"),
        w(2,"Teacher",  "معلم",     "muʿallim","শিক্ষক", "Shikshak","/ ˈtiːtʃər /","The teacher is wise.",        "المعلم حكيم.",               "শিক্ষক জ্ঞানী।"),
        w(2,"Student",  "طالب",     "ṭālib",   "ছাত্র",  "Chhattra","/ ˈstuːdənt /","He is a good student.",      "هو طالب جيد.",               "সে একজন ভালো ছাত্র।"),
        w(2,"Knowledge","علم",      "ʿilm",    "জ্ঞান",  "Gyān",   "/ ˈnɒlɪdʒ /", "Knowledge is power.",         "العلم قوة.",                 "জ্ঞানই শক্তি।"),
        w(2,"Write",    "كتابة",    "kitāba",  "লেখা",   "Lekhā",  "/ raɪt /",    "Write your name.",            "اكتب اسمك.",                 "তোমার নাম লেখো।"),
        w(2,"Read",     "قراءة",    "qirāʾa", "পড়া",   "Paṛā",   "/ riːd /",    "Read every day.",             "اقرأ كل يوم.",               "প্রতিদিন পড়ো।"),
        w(2,"Pen",      "قلم",      "qalam",    "কলম",    "Kalam",  "/ pen /",     "Use a blue pen.",             "استخدم قلماً أزرق.",         "নীল কলম ব্যবহার করো।"),
        w(2,"Class",    "فصل",      "faṣl",    "ক্লাস",  "Klāsh",  "/ klæs /",    "The class starts now.",       "يبدأ الفصل الآن.",           "ক্লাস এখন শুরু হয়।"),
        w(2,"Exam",     "امتحان",   "imtiḥān", "পরীক্ষা","Parīkshā","/ ɪɡˈzæm /", "Study for the exam.",         "ادرس للامتحان.",             "পরীক্ষার জন্য পড়াশোনা করো।"),
        w(2,"University","جامعة",   "jāmiʿa",  "বিশ্ববিদ্যালয়","Bishwabidyalay","/ juːnɪˈvɜːrsɪti /","I study at university.","أدرس في الجامعة.","আমি বিশ্ববিদ্যালয়ে পড়ি।"),
        w(2,"Library",  "مكتبة",    "maktaba",  "পাঠাগার","Pāṭhāgār","/ ˈlaɪbreri /","Visit the library often.",   "زر المكتبة كثيراً.",         "প্রায়ই পাঠাগারে যাও।"),

        # ── FOOD & DRINK (3) ────────────────────────────────────
        w(3,"Rice",     "أرز",      "ʾaruzz",  "ভাত",    "Bhāt",   "/ raɪs /",    "Rice is our main food.",      "الأرز غذاؤنا الرئيسي.",      "ভাত আমাদের প্রধান খাবার।"),
        w(3,"Bread",    "خبز",      "khubz",    "রুটি",   "Ruṭi",   "/ bred /",    "Fresh bread is delicious.",   "الخبز الطازج لذيذ.",         "তাজা রুটি সুস্বাদু।"),
        w(3,"Milk",     "حليب",     "ḥalīb",   "দুধ",    "Dudh",   "/ mɪlk /",    "Drink milk daily.",           "اشرب الحليب يومياً.",        "প্রতিদিন দুধ পান করো।"),
        w(3,"Fish",     "سمك",      "samak",    "মাছ",    "Māch",   "/ fɪʃ /",     "Bangladeshis love fish.",     "يحب البنغلاديشيون السمك.",   "বাংলাদেশিরা মাছ ভালোবাসে।"),
        w(3,"Fruit",    "فاكهة",    "fākiha",  "ফল",     "Phal",   "/ fruːt /",   "Eat fresh fruit.",            "كل الفاكهة الطازجة.",        "তাজা ফল খাও।"),
        w(3,"Meat",     "لحم",      "laḥm",    "মাংস",   "Māngsha","/ miːt /",    "Cook the meat well.",         "اطبخ اللحم جيداً.",          "মাংস ভালো করে রান্না করো।"),
        w(3,"Egg",      "بيضة",     "bayḍa",   "ডিম",    "Ḍim",    "/ eɡ /",      "I eat one egg daily.",        "آكل بيضة واحدة يومياً.",     "আমি প্রতিদিন একটি ডিম খাই।"),
        w(3,"Vegetable","خضروات",   "khuḍrāwāt","সবজি",  "Sabji",  "/ ˈvedʒtəbl /","Eat more vegetables.",        "كل المزيد من الخضروات.",     "বেশি সবজি খাও।"),
        w(3,"Tea",      "شاي",      "shāy",    "চা",     "Chā",    "/ tiː /",     "Bangladeshis love tea.",      "يحب البنغلاديشيون الشاي.",   "বাংলাদেশিরা চা ভালোবাসে।"),
        w(3,"Sugar",    "سكر",      "sukkar",   "চিনি",   "Chini",  "/ ˈʃʊɡər /",  "Add less sugar.",             "أضف سكراً أقل.",             "কম চিনি দাও।"),
        w(3,"Salt",     "ملح",      "milḥ",    "লবণ",    "Labaṇ",  "/ sɔːlt /",   "Add a little salt.",          "أضف القليل من الملح.",       "একটু লবণ দাও।"),
        w(3,"Oil",      "زيت",      "zayt",     "তেল",    "Tel",    "/ ɔɪl /",     "Use less oil.",               "استخدم زيتاً أقل.",          "কম তেল ব্যবহার করো।"),

        # ── RELIGION (4) ────────────────────────────────────────
        w(4,"Peace",    "سلام",     "salām",   "শান্তি", "Shānti", "/ piːs /",    "Peace be upon you.",          "السلام عليكم.",              "আপনার উপর শান্তি বর্ষিত হোক।"),
        w(4,"Prayer",   "صلاة",     "ṣalāh",  "নামাজ",  "Nāmāz",  "/ preɪr /",   "Prayer is important.",        "الصلاة مهمة.",               "নামাজ গুরুত্বপূর্ণ।"),
        w(4,"Faith",    "إيمان",    "ʾīmān",  "ঈমান",   "Īmān",   "/ feɪθ /",    "Keep your faith strong.",     "احتفظ بإيمانك قوياً.",       "তোমার ঈমান মজবুত রাখো।"),
        w(4,"Mercy",    "رحمة",     "raḥma",  "রহমত",   "Rahamat","/ ˈmɜːrsi /",  "God's mercy is great.",       "رحمة الله عظيمة.",           "আল্লাহর রহমত মহান।"),
        w(4,"Gratitude","شكر",      "shukr",   "কৃতজ্ঞতা","Kṛitajnatā","/ ˈɡrætɪtjuːd /","Show gratitude always.","أظهر الشكر دائماً.",        "সবসময় কৃতজ্ঞতা প্রকাশ করো।"),
        w(4,"Mosque",   "مسجد",     "masjid",  "মসজিদ",  "Masjid", "/ mɒsk /",    "Pray at the mosque.",         "صلِّ في المسجد.",            "মসজিদে নামাজ পড়ো।"),
        w(4,"Quran",    "قرآن",     "Qurʾān", "কুরআন",  "Kurān",  "/ kʊˈrɑːn /", "Read the Quran daily.",       "اقرأ القرآن يومياً.",        "প্রতিদিন কুরআন পড়ো।"),
        w(4,"Fasting",  "صيام",     "ṣiyām",  "রোজা",   "Rozā",   "/ ˈfɑːstɪŋ /","Fasting purifies the soul.",  "الصيام يطهر النفس.",         "রোজা আত্মাকে পবিত্র করে।"),
        w(4,"God",      "الله",     "Allāh",  "আল্লাহ", "Allāh",  "/ ɡɒd /",     "God is great.",               "الله أكبر.",                 "আল্লাহ মহান।"),
        w(4,"Blessing", "بركة",     "baraka",  "বরকত",   "Barakat","/ ˈblesɪŋ /", "May God bless you.",          "بارك الله فيك.",             "আল্লাহ আপনাকে বরকত দিন।"),

        # ── NATURE (5) ──────────────────────────────────────────
        w(5,"Sun",      "شمس",      "shams",   "সূর্য",  "Sūrya",  "/ sʌn /",     "The sun rises in the east.",  "تشرق الشمس من الشرق.",       "সূর্য পূর্বে উদিত হয়।"),
        w(5,"Moon",     "قمر",      "qamar",   "চাঁদ",   "Chānd",  "/ muːn /",    "The moon is beautiful.",      "القمر جميل.",                "চাঁদ সুন্দর।"),
        w(5,"Rain",     "مطر",      "maṭar",  "বৃষ্টি",  "Bṛiṣṭi", "/ reɪn /",    "The rain is heavy today.",    "المطر غزير اليوم.",          "আজ বৃষ্টি ভারী।"),
        w(5,"Tree",     "شجرة",     "shajara", "গাছ",    "Gāch",   "/ triː /",    "Trees give us oxygen.",       "الأشجار تعطينا الأكسجين.",   "গাছ আমাদের অক্সিজেন দেয়।"),
        w(5,"River",    "نهر",      "nahr",    "নদী",    "Nadi",   "/ ˈrɪvər /",  "Bangladesh has many rivers.", "بنغلاديش لديها أنهار كثيرة.","বাংলাদেশে অনেক নদী আছে।"),
        w(5,"Sky",      "سماء",     "samāʾ",  "আকাশ",   "Ākāsh",  "/ skaɪ /",    "The sky is blue.",            "السماء زرقاء.",              "আকাশ নীল।"),
        w(5,"Wind",     "رياح",     "riyāḥ",  "বাতাস",  "Bātās",  "/ wɪnd /",    "The wind is cool.",           "الرياح باردة.",              "বাতাস শীতল।"),
        w(5,"Mountain", "جبل",      "jabal",   "পাহাড়",  "Pāhāṛ",  "/ ˈmaʊntɪn /","The mountain is high.",       "الجبل مرتفع.",               "পাহাড় উঁচু।"),
        w(5,"Sea",      "بحر",      "baḥr",   "সমুদ্র",  "Samudra","/ siː /",     "The sea is vast.",            "البحر شاسع.",                "সমুদ্র বিশাল।"),
        w(5,"Flower",   "زهرة",     "zahra",   "ফুল",    "Phul",   "/ ˈflaʊər /", "The flower is beautiful.",    "الزهرة جميلة.",              "ফুলটি সুন্দর।"),
        w(5,"Bird",     "طائر",     "ṭāʾir",  "পাখি",   "Pākhi",  "/ bɜːrd /",   "The bird sings sweetly.",     "الطائر يغني بحلاوة.",        "পাখিটি মিষ্টি গান গায়।"),
        w(5,"Fish",     "سمكة",     "samaka",  "মাছ",    "Māch",   "/ fɪʃ /",     "Fish live in water.",         "تعيش الأسماك في الماء.",     "মাছ পানিতে বাস করে।"),

        # ── HUMAN BODY (6) ──────────────────────────────────────
        w(6,"Head",     "رأس",      "raʾs",   "মাথা",   "Māthā",  "/ hed /",     "My head hurts.",              "رأسي يؤلمني.",               "আমার মাথা ব্যথা করছে।"),
        w(6,"Eye",      "عين",      "ʿayn",   "চোখ",    "Chokh",  "/ aɪ /",     "Her eyes are brown.",         "عيناها بنيتان.",             "তার চোখ বাদামী।"),
        w(6,"Ear",      "أذن",      "ʾudhun", "কান",    "Kān",    "/ ɪər /",     "Listen with your ears.",      "استمع بأذنيك.",              "কান দিয়ে শোনো।"),
        w(6,"Nose",     "أنف",      "ʾanf",   "নাক",    "Nāk",    "/ noʊz /",    "I have a cold in my nose.",   "أنفي مزكوم.",                "আমার নাক সর্দি।"),
        w(6,"Mouth",    "فم",       "fam",     "মুখ",    "Mukh",   "/ maʊθ /",    "Brush your teeth twice.",     "نظف أسنانك مرتين.",          "দিনে দুইবার দাঁত মাজো।"),
        w(6,"Hand",     "يد",       "yad",     "হাত",    "Hāt",    "/ hænd /",    "Wash your hands often.",      "اغسل يديك كثيراً.",          "ঘন ঘন হাত ধুও।"),
        w(6,"Foot",     "قدم",      "qadam",   "পা",     "Pā",     "/ fʊt /",     "Rest your feet.",             "أرح قدميك.",                 "পা বিশ্রাম দাও।"),
        w(6,"Heart",    "قلب",      "qalb",    "হৃদয়",  "Hṛdaya", "/ hɑːrt /",   "The heart pumps blood.",      "القلب يضخ الدم.",            "হৃদয় রক্ত পাম্প করে।"),
        w(6,"Blood",    "دم",       "dam",     "রক্ত",   "Rakta",  "/ blʌd /",    "Blood is red.",               "الدم أحمر.",                 "রক্ত লাল।"),
        w(6,"Bone",     "عظم",      "ʿaẓm",   "হাড়",   "Hāṛ",    "/ boʊn /",    "Bones support our body.",     "العظام تدعم جسمنا.",         "হাড় আমাদের শরীর ধরে রাখে।"),

        # ── COLORS (7) ──────────────────────────────────────────
        w(7,"Red",      "أحمر",     "ʾaḥmar", "লাল",    "Lāl",    "/ red /",     "The rose is red.",            "الوردة حمراء.",              "গোলাপ লাল।"),
        w(7,"Blue",     "أزرق",     "ʾazraq", "নীল",    "Nīl",    "/ bluː /",    "The sky is blue.",            "السماء زرقاء.",              "আকাশ নীল।"),
        w(7,"Green",    "أخضر",     "ʾakhḍar","সবুজ",   "Sabuj",  "/ ɡriːn /",   "Grass is green.",             "العشب أخضر.",                "ঘাস সবুজ।"),
        w(7,"White",    "أبيض",     "ʾabyaḍ", "সাদা",   "Sādā",   "/ waɪt /",    "Snow is white.",              "الثلج أبيض.",                "তুষার সাদা।"),
        w(7,"Black",    "أسود",     "ʾaswad", "কালো",   "Kālo",   "/ blæk /",    "The night is black.",         "الليل أسود.",                "রাত কালো।"),
        w(7,"Yellow",   "أصفر",     "ʾaṣfar", "হলুদ",   "Halud",  "/ ˈjeloʊ /",  "The sun is yellow.",          "الشمس صفراء.",               "সূর্য হলুদ।"),
        w(7,"Orange",   "برتقالي",  "burtuqāli","কমলা",  "Kamalā", "/ ˈɒrɪndʒ /", "Oranges are orange.",         "البرتقال برتقالي اللون.",    "কমলা ফল কমলা রঙের।"),
        w(7,"Purple",   "بنفسجي",   "banafsaji","বেগুনি", "Beguni", "/ ˈpɜːrpl /", "I love purple flowers.",      "أحب الزهور البنفسجية.",      "আমি বেগুনি ফুল ভালোবাসি।"),
        w(7,"Pink",     "وردي",     "wardī",  "গোলাপি", "Golāpi", "/ pɪŋk /",    "Her dress is pink.",          "فستانها وردي.",              "তার পোশাক গোলাপি।"),
        w(7,"Brown",    "بني",      "bunnī",  "বাদামি",  "Bādāmi", "/ braʊn /",   "The soil is brown.",          "التربة بنية.",               "মাটি বাদামি।"),

        # ── NUMBERS (8) ─────────────────────────────────────────
        w(8,"One",      "واحد",     "wāḥid",  "এক",     "Ek",     "/ wʌn /",     "I have one book.",            "لدي كتاب واحد.",             "আমার একটি বই আছে।"),
        w(8,"Two",      "اثنان",    "ithnān", "দুই",    "Dui",    "/ tuː /",     "I have two hands.",           "لدي يدان اثنتان.",           "আমার দুটি হাত আছে।"),
        w(8,"Three",    "ثلاثة",    "thalātha","তিন",   "Teen",   "/ θriː /",    "Three days passed.",          "مرت ثلاثة أيام.",            "তিনটি দিন পার হয়েছে।"),
        w(8,"Four",     "أربعة",    "ʾarbaʿa","চার",    "Chār",   "/ fɔːr /",    "Four seasons in a year.",     "أربعة فصول في السنة.",       "এক বছরে চারটি ঋতু।"),
        w(8,"Five",     "خمسة",     "khamsa",  "পাঁচ",   "Pānch",  "/ faɪv /",    "Five fingers on each hand.",  "خمسة أصابع في كل يد.",       "প্রতিটি হাতে পাঁচটি আঙুল।"),
        w(8,"Ten",      "عشرة",     "ʿashara","দশ",     "Dash",   "/ ten /",     "Count to ten.",               "عدّ حتى عشرة.",              "দশ পর্যন্ত গণনা করো।"),
        w(8,"Hundred",  "مئة",      "miʾa",   "একশত",   "Ekshata","/ ˈhʌndrəd /","One hundred percent.",        "مئة بالمئة.",                "একশত ভাগ।"),
        w(8,"Thousand", "ألف",      "ʾalf",   "এক হাজার","Ek hāzār","/ ˈθaʊzənd /","One thousand taka.",         "ألف تاكا.",                  "এক হাজার টাকা।"),

        # ── TRAVEL (9) ──────────────────────────────────────────
        w(9,"Airport",  "مطار",     "maṭār",  "বিমানবন্দর","Bimānbandar","/ ˈeərpɔːrt /","Go to the airport early.","اذهب إلى المطار مبكراً.",   "সকালে বিমানবন্দরে যাও।",2),
        w(9,"Passport", "جواز سفر", "jawāz safar","পাসপোর্ট","Pāspôrṭ","/ ˈpæspɔːrt /","Show your passport.",      "أرِ جواز سفرك.",            "তোমার পাসপোর্ট দেখাও।",2),
        w(9,"Ticket",   "تذكرة",    "tadhkira","টিকেট",  "Ṭikeṭ",  "/ ˈtɪkɪt /",  "Buy a ticket online.",        "اشترِ تذكرة عبر الإنترنت.", "অনলাইনে টিকেট কিনুন।",2),
        w(9,"Hotel",    "فندق",     "funduq",  "হোটেল",  "Hoṭel",  "/ hoʊˈtel /", "Book a good hotel.",          "احجز فندقاً جيداً.",         "একটি ভালো হোটেল বুক করুন।",2),
        w(9,"Bus",      "حافلة",    "ḥāfila",  "বাস",    "Bās",    "/ bʌs /",     "Take the bus to town.",       "خذ الحافلة إلى المدينة.",    "শহরে বাসে যাও।",2),
        w(9,"Train",    "قطار",     "qiṭār",  "ট্রেন",  "Ṭren",   "/ treɪn /",   "The train is fast.",          "القطار سريع.",               "ট্রেন দ্রুত।",2),
        w(9,"Plane",    "طائرة",    "ṭāʾira", "বিমান",  "Bimān",  "/ pleɪn /",   "The plane flies high.",       "الطائرة تحلق عالياً.",       "বিমান উঁচুতে উড়ে।",2),
        w(9,"Map",      "خريطة",    "kharīṭa","মানচিত্র","Mānchitra","/ mæp /",   "Use a map to navigate.",      "استخدم خريطة للتنقل.",       "পথ খুঁজতে মানচিত্র ব্যবহার করো।",2),

        # ── EMOTIONS (10) ───────────────────────────────────────
        w(10,"Happy",   "سعيد",     "saʿīd",  "সুখী",   "Sukhi",  "/ ˈhæpi /",   "I am very happy today.",      "أنا سعيد جداً اليوم.",       "আমি আজ খুব সুখী।",2),
        w(10,"Sad",     "حزين",     "ḥazīn",  "দুঃখী",  "Dukhī",  "/ sæd /",     "Why are you sad?",            "لماذا أنت حزين؟",            "তুমি কেন দুঃখী?",2),
        w(10,"Angry",   "غاضب",     "ghāḍib", "রাগান্বিত","Rāgānwita","/ ˈæŋɡri /","Do not be angry.",            "لا تغضب.",                   "রাগ করো না।",2),
        w(10,"Love",    "حب",       "ḥubb",   "ভালোবাসা","Bhālobāsā","/ lʌv /",   "Love is a beautiful feeling.","الحب شعور جميل.",            "ভালোবাসা একটি সুন্দর অনুভূতি।",2),
        w(10,"Fear",    "خوف",      "khawf",   "ভয়",    "Bhay",   "/ fɪər /",    "Do not have fear.",           "لا تخف.",                    "ভয় পেও না।",2),
        w(10,"Hope",    "أمل",      "ʾamal",  "আশা",    "Āshā",   "/ hoʊp /",    "Never lose hope.",            "لا تفقد الأمل أبداً.",       "কখনো আশা হারিও না।",2),
        w(10,"Smile",   "ابتسامة",  "ibtisāma","হাসি",   "Hāsi",   "/ smaɪl /",   "Your smile is beautiful.",    "ابتسامتك جميلة.",            "তোমার হাসি সুন্দর।",2),
        w(10,"Patience","صبر",      "ṣabr",   "ধৈর্য",  "Dhairy", "/ ˈpeɪʃəns /","Have patience always.",        "كن صبوراً دائماً.",          "সবসময় ধৈর্য রাখো।",2),

        # ── TIME & DAYS (11) ────────────────────────────────────
        w(11,"Today",   "اليوم",    "al-yawm", "আজ",     "Āj",     "/ təˈdeɪ /",  "Today is a good day.",        "اليوم يوم جيد.",             "আজ একটি ভালো দিন।"),
        w(11,"Tomorrow","غداً",     "ghadan",  "আগামীকাল","Āgāmīkāl","/ təˈmɒroʊ /","Tomorrow is Friday.",       "غداً هو الجمعة.",            "আগামীকাল শুক্রবার।"),
        w(11,"Yesterday","أمس",     "ʾams",    "গতকাল",  "Gatakāl","/ ˈjestərdeɪ /","Yesterday was nice.",       "كان أمس رائعاً.",            "গতকাল চমৎকার ছিল।"),
        w(11,"Monday",  "الاثنين",  "al-ithnayn","সোমবার","Somabār","/ ˈmʌndeɪ /", "Monday is a work day.",       "الاثنين يوم عمل.",           "সোমবার কাজের দিন।"),
        w(11,"Friday",  "الجمعة",   "al-jumʿa","শুক্রবার","Shukrabār","/ ˈfraɪdeɪ /","Friday is holy day.",       "الجمعة يوم مقدس.",           "শুক্রবার পবিত্র দিন।"),
        w(11,"Week",    "أسبوع",    "ʾusbūʿ", "সপ্তাহ", "Saptāh", "/ wiːk /",    "Seven days in a week.",       "سبعة أيام في الأسبوع.",      "এক সপ্তাহে সাত দিন।"),
        w(11,"Month",   "شهر",      "shahr",   "মাস",    "Māsh",   "/ mʌnθ /",    "This month is Ramadan.",      "هذا الشهر هو رمضان.",        "এই মাস রমজান।"),
        w(11,"Year",    "سنة",      "sana",    "বছর",    "Bachhar","/ jɪər /",    "Happy new year!",             "سنة جديدة سعيدة!",           "শুভ নববর্ষ!"),
        w(11,"Hour",    "ساعة",     "sāʿa",   "ঘণ্টা",  "Ghaṇṭā", "/ ˈaʊər /",   "Wait one hour please.",       "انتظر ساعة واحدة من فضلك.", "অনুগ্রহ করে এক ঘণ্টা অপেক্ষা করুন।"),
        w(11,"Minute",  "دقيقة",    "daqīqa", "মিনিট",  "Miniṭ",  "/ ˈmɪnɪt /",  "Just five more minutes.",     "خمس دقائق فقط.",             "মাত্র আরো পাঁচ মিনিট।"),
    ]

    for word in words:
        db.add(word)

    db.commit()
    db.close()
    print(f"✅ Seeded {len(categories)} categories and {len(words)} words successfully!")

if __name__ == "__main__":
    seed_extended()
