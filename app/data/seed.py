import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.database.db import SessionLocal, engine
from app.models.models import Base, Category, Word

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    if db.query(Category).count() > 0:
        print("Already seeded.")
        db.close()
        return
    cats = [
        Category(name_en="Daily Life", name_ar="الحياة اليومية", name_bn="দৈনন্দিন জীবন", icon="sun", level=1),
        Category(name_en="Family",     name_ar="العائلة",        name_bn="পরিবার",          icon="users", level=1),
        Category(name_en="Education",  name_ar="التعليم",        name_bn="শিক্ষা",           icon="book", level=1),
        Category(name_en="Food",       name_ar="الطعام",         name_bn="খাবার",            icon="salad", level=1),
        Category(name_en="Religion",   name_ar="الدين",          name_bn="ধর্ম",             icon="heart", level=2),
        Category(name_en="Nature",     name_ar="الطبيعة",        name_bn="প্রকৃতি",           icon="tree", level=2),
    ]
    for c in cats:
        db.add(c)
    db.flush()

    words = [
        Word(category_id=cats[0].id, english="Water",   arabic="ماء",     arabic_romanized="māʾ",      bangla="পানি",    bangla_romanized="Pāni",    phonetic_en="/ ˈwɔːtər /", example_en="Drink water daily.",       example_ar="اشرب الماء يومياً.",         example_bn="প্রতিদিন পানি পান করুন।", level=1),
        Word(category_id=cats[0].id, english="House",   arabic="بيت",     arabic_romanized="bayt",     bangla="বাড়ি",   bangla_romanized="Bāṛi",    phonetic_en="/ haʊs /",    example_en="This is my house.",        example_ar="هذا بيتي.",                  example_bn="এটি আমার বাড়ি।",          level=1),
        Word(category_id=cats[0].id, english="Morning", arabic="صباح",    arabic_romanized="ṣabāḥ",   bangla="সকাল",   bangla_romanized="Sakāl",   phonetic_en="/ ˈmɔːrnɪŋ /",example_en="Good morning!",            example_ar="صباح الخير!",                example_bn="শুভ সকাল!",               level=1),
        Word(category_id=cats[0].id, english="Work",    arabic="عمل",     arabic_romanized="ʿamal",   bangla="কাজ",    bangla_romanized="Kāj",     phonetic_en="/ wɜːrk /",   example_en="Hard work pays off.",      example_ar="العمل الجاد يؤتي ثماره.",    example_bn="কঠোর পরিশ্রম ফল দেয়।",  level=1),
        Word(category_id=cats[0].id, english="Time",    arabic="وقت",     arabic_romanized="waqt",    bangla="সময়",   bangla_romanized="Samay",   phonetic_en="/ taɪm /",    example_en="Time is precious.",        example_ar="الوقت ثمين.",                example_bn="সময় মূল্যবান।",           level=1),
        Word(category_id=cats[0].id, english="Money",   arabic="مال",     arabic_romanized="māl",     bangla="টাকা",   bangla_romanized="Ṭākā",    phonetic_en="/ ˈmʌni /",   example_en="I need money.",            example_ar="أحتاج إلى المال.",           example_bn="আমার টাকা দরকার।",        level=1),
        Word(category_id=cats[1].id, english="Mother",  arabic="أم",      arabic_romanized="ʾumm",    bangla="মা",     bangla_romanized="Mā",      phonetic_en="/ ˈmʌðər /",  example_en="My mother is kind.",       example_ar="أمي طيبة.",                  example_bn="আমার মা দয়ালু।",          level=1),
        Word(category_id=cats[1].id, english="Father",  arabic="أب",      arabic_romanized="ʾab",     bangla="বাবা",   bangla_romanized="Bābā",    phonetic_en="/ ˈfɑːðər /", example_en="My father works hard.",    example_ar="أبي يعمل بجد.",              example_bn="আমার বাবা পরিশ্রম করেন।", level=1),
        Word(category_id=cats[1].id, english="Brother", arabic="أخ",      arabic_romanized="ʾakh",    bangla="ভাই",    bangla_romanized="Bhāi",    phonetic_en="/ ˈbrʌðər /", example_en="I have one brother.",      example_ar="لدي أخ واحد.",               example_bn="আমার একজন ভাই আছে।",      level=1),
        Word(category_id=cats[1].id, english="Sister",  arabic="أخت",     arabic_romanized="ʾukht",   bangla="বোন",    bangla_romanized="Bon",     phonetic_en="/ ˈsɪstər /", example_en="My sister is smart.",      example_ar="أختي ذكية.",                 example_bn="আমার বোন বুদ্ধিমান।",     level=1),
        Word(category_id=cats[1].id, english="Family",  arabic="عائلة",   arabic_romanized="ʿāʾila",  bangla="পরিবার", bangla_romanized="Paribār", phonetic_en="/ ˈfæmɪli /", example_en="Family is everything.",   example_ar="العائلة هي كل شيء.",         example_bn="পরিবারই সব কিছু।",        level=1),
        Word(category_id=cats[2].id, english="Book",    arabic="كتاب",    arabic_romanized="kitāb",   bangla="বই",     bangla_romanized="Boi",     phonetic_en="/ bʊk /",     example_en="Read the book.",           example_ar="اقرأ الكتاب.",               example_bn="বইটি পড়ুন।",             level=1),
        Word(category_id=cats[2].id, english="School",  arabic="مدرسة",   arabic_romanized="madrasa", bangla="স্কুল",  bangla_romanized="Skul",    phonetic_en="/ skuːl /",   example_en="Go to school daily.",      example_ar="اذهب إلى المدرسة يومياً.",   example_bn="প্রতিদিন স্কুলে যাও।",   level=1),
        Word(category_id=cats[2].id, english="Teacher", arabic="معلم",    arabic_romanized="muʿallim",bangla="শিক্ষক", bangla_romanized="Shikshak",phonetic_en="/ ˈtiːtʃər /",example_en="The teacher is wise.",     example_ar="المعلم حكيم.",               example_bn="শিক্ষক জ্ঞানী।",          level=1),
        Word(category_id=cats[2].id, english="Knowledge",arabic="علم",    arabic_romanized="ʿilm",   bangla="জ্ঞান",  bangla_romanized="Gyān",    phonetic_en="/ ˈnɒlɪdʒ /",example_en="Knowledge is power.",     example_ar="العلم قوة.",                 example_bn="জ্ঞানই শক্তি।",           level=1),
        Word(category_id=cats[3].id, english="Rice",    arabic="أرز",     arabic_romanized="ʾaruzz",  bangla="ভাত",    bangla_romanized="Bhāt",    phonetic_en="/ raɪs /",    example_en="Rice is our main food.",   example_ar="الأرز غذاؤنا الرئيسي.",     example_bn="ভাত আমাদের প্রধান খাবার।",level=1),
        Word(category_id=cats[3].id, english="Fish",    arabic="سمك",     arabic_romanized="samak",   bangla="মাছ",    bangla_romanized="Māch",    phonetic_en="/ fɪʃ /",     example_en="Bangladeshis love fish.",  example_ar="يحب البنغلاديشيون السمك.",   example_bn="বাংলাদেশিরা মাছ ভালোবাসে।",level=1),
        Word(category_id=cats[3].id, english="Milk",    arabic="حليب",    arabic_romanized="ḥalīb",   bangla="দুধ",    bangla_romanized="Dudh",    phonetic_en="/ mɪlk /",    example_en="Drink milk daily.",        example_ar="اشرب الحليب يومياً.",        example_bn="প্রতিদিন দুধ পান করো।",  level=1),
        Word(category_id=cats[3].id, english="Fruit",   arabic="فاكهة",   arabic_romanized="fākiha",  bangla="ফল",     bangla_romanized="Phal",    phonetic_en="/ fruːt /",   example_en="Eat fresh fruit.",         example_ar="كل الفاكهة الطازجة.",        example_bn="তাজা ফল খাও।",            level=1),
        Word(category_id=cats[4].id, english="Peace",   arabic="سلام",    arabic_romanized="salām",   bangla="শান্তি", bangla_romanized="Shānti",  phonetic_en="/ piːs /",    example_en="Peace be upon you.",       example_ar="السلام عليكم.",              example_bn="আপনার উপর শান্তি বর্ষিত হোক।",level=1),
        Word(category_id=cats[4].id, english="Prayer",  arabic="صلاة",    arabic_romanized="ṣalāh",   bangla="নামাজ",  bangla_romanized="Nāmāz",   phonetic_en="/ preɪr /",   example_en="Prayer is important.",     example_ar="الصلاة مهمة.",               example_bn="নামাজ গুরুত্বপূর্ণ।",    level=1),
        Word(category_id=cats[4].id, english="Faith",   arabic="إيمان",   arabic_romanized="ʾīmān",   bangla="ঈমান",   bangla_romanized="Īmān",    phonetic_en="/ feɪθ /",    example_en="Keep your faith strong.",  example_ar="احتفظ بإيمانك قوياً.",       example_bn="তোমার ঈমান মজবুত রাখো।", level=1),
        Word(category_id=cats[5].id, english="Sun",     arabic="شمس",     arabic_romanized="shams",   bangla="সূর্য",  bangla_romanized="Sūrya",   phonetic_en="/ sʌn /",     example_en="The sun rises in the east.",example_ar="تشرق الشمس من الشرق.",      example_bn="সূর্য পূর্বে উদিত হয়।",  level=1),
        Word(category_id=cats[5].id, english="Moon",    arabic="قمر",     arabic_romanized="qamar",   bangla="চাঁদ",   bangla_romanized="Chānd",   phonetic_en="/ muːn /",    example_en="The moon is beautiful.",   example_ar="القمر جميل.",                example_bn="চাঁদ সুন্দর।",            level=1),
        Word(category_id=cats[5].id, english="Rain",    arabic="مطر",     arabic_romanized="maṭar",   bangla="বৃষ্টি", bangla_romanized="Bṛiṣṭi",  phonetic_en="/ reɪn /",    example_en="The rain is heavy today.", example_ar="المطر غزير اليوم.",          example_bn="আজ বৃষ্টি ভারী।",         level=1),
        Word(category_id=cats[5].id, english="River",   arabic="نهر",     arabic_romanized="nahr",    bangla="নদী",    bangla_romanized="Nadi",    phonetic_en="/ ˈrɪvər /",  example_en="Bangladesh has many rivers.",example_ar="بنغلاديش لديها أنهار كثيرة.",example_bn="বাংলাদেশে অনেক নদী আছে।", level=1),
    ]
    for w in words:
        db.add(w)
    db.commit()
    db.close()
    print(f"✅ Seeded {len(cats)} categories and {len(words)} words!")

if __name__ == "__main__":
    seed()
