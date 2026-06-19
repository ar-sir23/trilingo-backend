import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from app.database.db import SessionLocal, engine
from app.models.models import Base, Level, Chapter, Lesson, VocabItem, Sentence

def seed_chapters():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    if db.query(Chapter).count() > 0:
        print("Chapters already seeded.")
        db.close()
        return

    # ── LEVELS ───────────────────────────────────────────
    levels = [
        Level(number=1, name_en="Beginner",     name_ar="مُبْتَدِئ",    name_bn="প্রাথমিক",    description="Basic vocabulary, greetings, family and daily life.", xp_required=0),
        Level(number=2, name_en="Intermediate", name_ar="مُتَوَسِّط",   name_bn="মধ্যবর্তী",   description="Shopping, travel, emotions and Islamic phrases.",       xp_required=500),
        Level(number=3, name_en="Advanced",     name_ar="مُتَقَدِّم",   name_bn="উন্নত",        description="Quran, business, literature and advanced topics.",     xp_required=1500),
    ]
    for l in levels:
        db.add(l)
    db.flush()

    # ── CHAPTER 1 ─────────────────────────────────────────
    ch1 = Chapter(
        level_id=levels[0].id, number=1, order_index=1,
        title_en="Greetings & Salutations",
        title_ar="اَلتَّحِيَّاتُ وَالسَّلَامُ",
        title_bn="অভিবাদন ও সালাম",
        description="Learn essential Islamic greetings and everyday salutations in Arabic, English and Bangla.",
        xp_reward=150
    )
    db.add(ch1)
    db.flush()

    # ── LESSON 1A — Vocabulary ────────────────────────────
    les_vocab = Lesson(chapter_id=ch1.id, type="vocabulary", order_index=1,
                       title_en="Greetings vocabulary", xp_reward=50)
    db.add(les_vocab)
    db.flush()

    vocab = [
        VocabItem(lesson_id=les_vocab.id, order_index=1,
            english="Peace be upon you",
            arabic="السلام عليكم",
            arabic_harakat="اَلسَّلَامُ عَلَيْكُمْ",
            arabic_romanized="As-salāmu ʿalaykum",
            bangla="আস্সালামু আলাইকুম",
            bangla_romanized="Assalamu alaikum",
            phonetic_en="/ as-sa-LA-mu a-LAY-kum /"),
        VocabItem(lesson_id=les_vocab.id, order_index=2,
            english="And upon you peace",
            arabic="وعليكم السلام",
            arabic_harakat="وَعَلَيْكُمُ السَّلَامُ",
            arabic_romanized="Wa ʿalaykumu s-salām",
            bangla="ওয়া আলাইকুমুস সালাম",
            bangla_romanized="Wa alaikumus salam",
            phonetic_en="/ wa-a-LAY-ku-mus-sa-LAM /"),
        VocabItem(lesson_id=les_vocab.id, order_index=3,
            english="Good morning",
            arabic="صباح الخير",
            arabic_harakat="صَبَاحُ الْخَيْرِ",
            arabic_romanized="Ṣabāḥu l-khayr",
            bangla="শুভ সকাল",
            bangla_romanized="Shuvo sokal",
            phonetic_en="/ sa-BA-hu l-KHAYR /"),
        VocabItem(lesson_id=les_vocab.id, order_index=4,
            english="Good morning (reply)",
            arabic="صباح النور",
            arabic_harakat="صَبَاحُ النُّورِ",
            arabic_romanized="Ṣabāḥu n-nūr",
            bangla="শুভ সকাল (উত্তর)",
            bangla_romanized="Shuvo sokal (uttor)",
            phonetic_en="/ sa-BA-hu n-NUR /"),
        VocabItem(lesson_id=les_vocab.id, order_index=5,
            english="Good evening",
            arabic="مساء الخير",
            arabic_harakat="مَسَاءُ الْخَيْرِ",
            arabic_romanized="Masāʾu l-khayr",
            bangla="শুভ সন্ধ্যা",
            bangla_romanized="Shuvo sandhya",
            phonetic_en="/ ma-SA-u l-KHAYR /"),
        VocabItem(lesson_id=les_vocab.id, order_index=6,
            english="Welcome",
            arabic="أهلاً وسهلاً",
            arabic_harakat="أَهْلاً وَسَهْلاً",
            arabic_romanized="Ahlan wa sahlan",
            bangla="স্বাগতম",
            bangla_romanized="Shagotom",
            phonetic_en="/ AH-lan wa-SAH-lan /"),
        VocabItem(lesson_id=les_vocab.id, order_index=7,
            english="How are you?",
            arabic="كيف حالك؟",
            arabic_harakat="كَيْفَ حَالُكَ؟",
            arabic_romanized="Kayfa ḥāluk?",
            bangla="আপনি কেমন আছেন?",
            bangla_romanized="Apni kemon achen?",
            phonetic_en="/ KAY-fa HA-luk /"),
        VocabItem(lesson_id=les_vocab.id, order_index=8,
            english="I am fine, praise God",
            arabic="بخير، الحمد لله",
            arabic_harakat="بِخَيْرٍ، اَلْحَمْدُ لِلَّهِ",
            arabic_romanized="Bi-khayr, al-ḥamdu lillāh",
            bangla="ভালো আছি, আলহামদুলিল্লাহ",
            bangla_romanized="Bhalo achi, alhamdulillah",
            phonetic_en="/ bi-KHAYR al-HAM-du lil-LAH /"),
        VocabItem(lesson_id=les_vocab.id, order_index=9,
            english="Thank you",
            arabic="شكراً",
            arabic_harakat="شُكْراً",
            arabic_romanized="Shukran",
            bangla="ধন্যবাদ",
            bangla_romanized="Dhonyobad",
            phonetic_en="/ SHUK-ran /"),
        VocabItem(lesson_id=les_vocab.id, order_index=10,
            english="You are welcome",
            arabic="عفواً",
            arabic_harakat="عَفْواً",
            arabic_romanized="ʿAfwan",
            bangla="আপনাকে স্বাগতম",
            bangla_romanized="Apnake shagotom",
            phonetic_en="/ AF-wan /"),
    ]
    for v in vocab:
        db.add(v)

    # ── LESSON 1B — Sentences ─────────────────────────────
    les_sent = Lesson(chapter_id=ch1.id, type="sentences", order_index=2,
                      title_en="Greetings in conversation", xp_reward=50)
    db.add(les_sent)
    db.flush()

    sentences = [
        Sentence(lesson_id=les_sent.id, order_index=1,
            english="Peace be upon you, how are you today?",
            arabic="السلام عليكم، كيف حالك اليوم؟",
            arabic_harakat="اَلسَّلَامُ عَلَيْكُمْ، كَيْفَ حَالُكَ الْيَوْمَ؟",
            arabic_romanized="As-salāmu ʿalaykum, kayfa ḥāluka l-yawm?",
            bangla="আস্সালামু আলাইকুম, আজ আপনি কেমন আছেন?",
            bangla_romanized="Assalamu alaikum, aaj apni kemon achen?"),
        Sentence(lesson_id=les_sent.id, order_index=2,
            english="And upon you peace, I am fine praise God.",
            arabic="وعليكم السلام، أنا بخير الحمد لله.",
            arabic_harakat="وَعَلَيْكُمُ السَّلَامُ، أَنَا بِخَيْرٍ اَلْحَمْدُ لِلَّهِ.",
            arabic_romanized="Wa ʿalaykumu s-salām, anā bi-khayr al-ḥamdu lillāh.",
            bangla="ওয়া আলাইকুমুস সালাম, আমি ভালো আছি আলহামদুলিল্লাহ।",
            bangla_romanized="Wa alaikumus salam, ami bhalo achi alhamdulillah."),
        Sentence(lesson_id=les_sent.id, order_index=3,
            english="Good morning, welcome to our school.",
            arabic="صباح الخير، أهلاً وسهلاً في مدرستنا.",
            arabic_harakat="صَبَاحُ الْخَيْرِ، أَهْلاً وَسَهْلاً فِي مَدْرَسَتِنَا.",
            arabic_romanized="Ṣabāḥu l-khayr, ahlan wa sahlan fī madrasatinā.",
            bangla="শুভ সকাল, আমাদের স্কুলে আপনাকে স্বাগতম।",
            bangla_romanized="Shuvo sokal, amader school-e apnake shagotom."),
        Sentence(lesson_id=les_sent.id, order_index=4,
            english="Thank you very much, you are very kind.",
            arabic="شكراً جزيلاً، أنت كريم جداً.",
            arabic_harakat="شُكْراً جَزِيلاً، أَنْتَ كَرِيمٌ جِدًّا.",
            arabic_romanized="Shukran jazīlan, anta karīmun jiddan.",
            bangla="অনেক অনেক ধন্যবাদ, আপনি অনেক দয়ালু।",
            bangla_romanized="Onek onek dhonyobad, apni onek dayalu."),
        Sentence(lesson_id=les_sent.id, order_index=5,
            english="Good evening, how was your day?",
            arabic="مساء الخير، كيف كان يومك؟",
            arabic_harakat="مَسَاءُ الْخَيْرِ، كَيْفَ كَانَ يَوْمُكَ؟",
            arabic_romanized="Masāʾu l-khayr, kayfa kāna yawmuk?",
            bangla="শুভ সন্ধ্যা, আপনার দিন কেমন ছিল?",
            bangla_romanized="Shuvo sandhya, apnar din kemon chilo?"),
    ]
    for s in sentences:
        db.add(s)

    # ── LESSON 1C — Pronunciation ─────────────────────────
    les_pron = Lesson(chapter_id=ch1.id, type="pronunciation", order_index=3,
                      title_en="Greetings pronunciation drill", xp_reward=50)
    db.add(les_pron)

    # ── LESSON 1D — Quiz ──────────────────────────────────
    les_quiz = Lesson(chapter_id=ch1.id, type="quiz", order_index=4,
                      title_en="Greetings chapter quiz", xp_reward=100)
    db.add(les_quiz)

    # ── CHAPTER 2 (locked) ────────────────────────────────
    ch2 = Chapter(
        level_id=levels[0].id, number=2, order_index=2,
        title_en="My Family",
        title_ar="عَائِلَتِي",
        title_bn="আমার পরিবার",
        description="Learn to talk about your family members in all three languages.",
        xp_reward=150
    )
    db.add(ch2)
    db.flush()

    les2_vocab = Lesson(chapter_id=ch2.id, type="vocabulary", order_index=1,
                        title_en="Family vocabulary", xp_reward=50)
    db.add(les2_vocab)
    db.flush()

    vocab2 = [
        VocabItem(lesson_id=les2_vocab.id, order_index=1,
            english="Mother", arabic="أم", arabic_harakat="أُمٌّ",
            arabic_romanized="Umm", bangla="মা", bangla_romanized="Ma",
            phonetic_en="/ ʌm /"),
        VocabItem(lesson_id=les2_vocab.id, order_index=2,
            english="Father", arabic="أب", arabic_harakat="أَبٌ",
            arabic_romanized="Ab", bangla="বাবা", bangla_romanized="Baba",
            phonetic_en="/ ab /"),
        VocabItem(lesson_id=les2_vocab.id, order_index=3,
            english="Brother", arabic="أخ", arabic_harakat="أَخٌ",
            arabic_romanized="Akh", bangla="ভাই", bangla_romanized="Bhai",
            phonetic_en="/ ax /"),
        VocabItem(lesson_id=les2_vocab.id, order_index=4,
            english="Sister", arabic="أخت", arabic_harakat="أُخْتٌ",
            arabic_romanized="Ukht", bangla="বোন", bangla_romanized="Bon",
            phonetic_en="/ uxt /"),
        VocabItem(lesson_id=les2_vocab.id, order_index=5,
            english="Son", arabic="ابن", arabic_harakat="اِبْنٌ",
            arabic_romanized="Ibn", bangla="ছেলে", bangla_romanized="Chele",
            phonetic_en="/ ibn /"),
        VocabItem(lesson_id=les2_vocab.id, order_index=6,
            english="Daughter", arabic="بنت", arabic_harakat="بِنْتٌ",
            arabic_romanized="Bint", bangla="মেয়ে", bangla_romanized="Meye",
            phonetic_en="/ bint /"),
        VocabItem(lesson_id=les2_vocab.id, order_index=7,
            english="Family", arabic="عائلة", arabic_harakat="عَائِلَةٌ",
            arabic_romanized="Aailah", bangla="পরিবার", bangla_romanized="Paribar",
            phonetic_en="/ a-I-la /"),
        VocabItem(lesson_id=les2_vocab.id, order_index=8,
            english="Grandfather", arabic="جد", arabic_harakat="جَدٌّ",
            arabic_romanized="Jadd", bangla="দাদা", bangla_romanized="Dada",
            phonetic_en="/ jadd /"),
        VocabItem(lesson_id=les2_vocab.id, order_index=9,
            english="Grandmother", arabic="جدة", arabic_harakat="جَدَّةٌ",
            arabic_romanized="Jadda", bangla="দাদি", bangla_romanized="Dadi",
            phonetic_en="/ JAD-da /"),
        VocabItem(lesson_id=les2_vocab.id, order_index=10,
            english="Child", arabic="طفل", arabic_harakat="طِفْلٌ",
            arabic_romanized="Tifl", bangla="শিশু", bangla_romanized="Shishu",
            phonetic_en="/ tifl /"),
    ]
    for v in vocab2:
        db.add(v)

    les2_sent = Lesson(chapter_id=ch2.id, type="sentences", order_index=2,
                       title_en="Family in conversation", xp_reward=50)
    db.add(les2_sent)
    db.flush()

    sentences2 = [
        Sentence(lesson_id=les2_sent.id, order_index=1,
            english="My mother is very kind and loving.",
            arabic="أمي طيبة ومحبة جداً.",
            arabic_harakat="أُمِّي طَيِّبَةٌ وَمُحِبَّةٌ جِدًّا.",
            arabic_romanized="Ummī ṭayyibatun wa muḥibbatun jiddan.",
            bangla="আমার মা অনেক দয়ালু এবং ভালোবাসায় পূর্ণ।",
            bangla_romanized="Amar ma onek dayalu ebong bhalobase purn."),
        Sentence(lesson_id=les2_sent.id, order_index=2,
            english="My father works hard for our family.",
            arabic="أبي يعمل بجد من أجل عائلتنا.",
            arabic_harakat="أَبِي يَعْمَلُ بِجِدٍّ مِنْ أَجْلِ عَائِلَتِنَا.",
            arabic_romanized="Abī yaʿmalu bi-jiddin min ajli ʿāʾilatinā.",
            bangla="আমার বাবা আমাদের পরিবারের জন্য কঠোর পরিশ্রম করেন।",
            bangla_romanized="Amar baba amader poribarer jonno kothor porishrom koren."),
        Sentence(lesson_id=les2_sent.id, order_index=3,
            english="I have one brother and two sisters.",
            arabic="لدي أخ واحد وأختان اثنتان.",
            arabic_harakat="لَدَيَّ أَخٌ وَاحِدٌ وَأُخْتَانِ اثْنَتَانِ.",
            arabic_romanized="Ladayya akhun wāḥidun wa ukhtāni thnatāni.",
            bangla="আমার একজন ভাই এবং দুইজন বোন আছে।",
            bangla_romanized="Amar ekjon bhai ebong duijon bon ache."),
        Sentence(lesson_id=les2_sent.id, order_index=4,
            english="The family is the foundation of society.",
            arabic="العائلة هي أساس المجتمع.",
            arabic_harakat="اَلْعَائِلَةُ هِيَ أَسَاسُ الْمُجْتَمَعِ.",
            arabic_romanized="Al-ʿāʾilatu hiya asāsu l-mujtamaʿ.",
            bangla="পরিবার হলো সমাজের ভিত্তি।",
            bangla_romanized="Poribar holo somajer bhitti."),
        Sentence(lesson_id=les2_sent.id, order_index=5,
            english="My grandfather tells us beautiful stories.",
            arabic="جدي يحكي لنا قصصاً جميلة.",
            arabic_harakat="جَدِّي يَحْكِي لَنَا قِصَصًا جَمِيلَةً.",
            arabic_romanized="Jaddī yaḥkī lanā qiṣaṣan jamīlatan.",
            bangla="আমার দাদা আমাদের সুন্দর গল্প বলেন।",
            bangla_romanized="Amar dada amader sundor golpo bolen."),
    ]
    for s in sentences2:
        db.add(s)

    les2_pron = Lesson(chapter_id=ch2.id, type="pronunciation", order_index=3,
                       title_en="Family pronunciation drill", xp_reward=50)
    db.add(les2_pron)
    les2_quiz = Lesson(chapter_id=ch2.id, type="quiz", order_index=4,
                       title_en="Family chapter quiz", xp_reward=100)
    db.add(les2_quiz)

    db.commit()
    db.close()
    print("Seeded 2 levels, 2 chapters, 20 vocab items, 10 sentences!")

if __name__ == "__main__":
    seed_chapters()
