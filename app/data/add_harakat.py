import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from app.database.db import SessionLocal, engine
from app.models.models import Word

harakat = {
    # Daily Life
    "Water":    "مَاءٌ",
    "House":    "بَيْتٌ",
    "Morning":  "صَبَاحٌ",
    "Evening":  "مَسَاءٌ",
    "Night":    "لَيْلٌ",
    "Work":     "عَمَلٌ",
    "Time":     "وَقْتٌ",
    "Money":    "مَالٌ",
    "Door":     "بَابٌ",
    "Road":     "طَرِيقٌ",
    "Market":   "سُوقٌ",
    "Sleep":    "نَوْمٌ",
    "Phone":    "هَاتِفٌ",
    "Clothes":  "مَلَابِسٌ",
    "Bath":     "حَمَّامٌ",
    # Family
    "Mother":      "أُمٌّ",
    "Father":      "أَبٌ",
    "Brother":     "أَخٌ",
    "Sister":      "أُخْتٌ",
    "Son":         "اِبْنٌ",
    "Daughter":    "بِنْتٌ",
    "Family":      "عَائِلَةٌ",
    "Husband":     "زَوْجٌ",
    "Wife":        "زَوْجَةٌ",
    "Child":       "طِفْلٌ",
    "Grandfather": "جَدٌّ",
    "Grandmother": "جَدَّةٌ",
    # Education
    "Book":        "كِتَابٌ",
    "School":      "مَدْرَسَةٌ",
    "Teacher":     "مُعَلِّمٌ",
    "Student":     "طَالِبٌ",
    "Knowledge":   "عِلْمٌ",
    "Write":       "كِتَابَةٌ",
    "Read":        "قِرَاءَةٌ",
    "Pen":         "قَلَمٌ",
    "Exam":        "اِمْتِحَانٌ",
    "Class":       "فَصْلٌ",
    "University":  "جَامِعَةٌ",
    "Library":     "مَكْتَبَةٌ",
    # Food & Drink
    "Rice":      "أَرُزٌّ",
    "Bread":     "خُبْزٌ",
    "Milk":      "حَلِيبٌ",
    "Fish":      "سَمَكٌ",
    "Fruit":     "فَاكِهَةٌ",
    "Meat":      "لَحْمٌ",
    "Egg":       "بَيْضَةٌ",
    "Tea":       "شَايٌ",
    "Sugar":     "سُكَّرٌ",
    "Salt":      "مِلْحٌ",
    "Vegetable": "خُضْرَوَاتٌ",
    "Oil":       "زَيْتٌ",
    # Religion
    "Peace":      "سَلَامٌ",
    "Prayer":     "صَلَاةٌ",
    "Faith":      "إِيمَانٌ",
    "Mercy":      "رَحْمَةٌ",
    "Mosque":     "مَسْجِدٌ",
    "Quran":      "قُرْآنٌ",
    "God":        "اَللهُ",
    "Fasting":    "صِيَامٌ",
    "Blessing":   "بَرَكَةٌ",
    "Gratitude":  "شُكْرٌ",
    # Nature
    "Sun":      "شَمْسٌ",
    "Moon":     "قَمَرٌ",
    "Rain":     "مَطَرٌ",
    "Tree":     "شَجَرَةٌ",
    "River":    "نَهْرٌ",
    "Sky":      "سَمَاءٌ",
    "Wind":     "رِيَاحٌ",
    "Mountain": "جَبَلٌ",
    "Sea":      "بَحْرٌ",
    "Flower":   "زَهْرَةٌ",
    "Bird":     "طَائِرٌ",
    "Star":     "نَجْمَةٌ",
    # Human Body
    "Head":  "رَأْسٌ",
    "Eye":   "عَيْنٌ",
    "Ear":   "أُذُنٌ",
    "Nose":  "أَنْفٌ",
    "Mouth": "فَمٌ",
    "Hand":  "يَدٌ",
    "Foot":  "قَدَمٌ",
    "Heart": "قَلْبٌ",
    "Blood": "دَمٌ",
    "Bone":  "عَظْمٌ",
    # Colors
    "Red":    "أَحْمَرُ",
    "Blue":   "أَزْرَقُ",
    "Green":  "أَخْضَرُ",
    "White":  "أَبْيَضُ",
    "Black":  "أَسْوَدُ",
    "Yellow": "أَصْفَرُ",
    "Orange": "بُرْتُقَالِيٌّ",
    "Purple": "بَنَفْسَجِيٌّ",
    "Pink":   "وَرْدِيٌّ",
    "Brown":  "بُنِّيٌّ",
    # Numbers
    "One":      "وَاحِدٌ",
    "Two":      "اِثْنَانِ",
    "Three":    "ثَلَاثَةٌ",
    "Four":     "أَرْبَعَةٌ",
    "Five":     "خَمْسَةٌ",
    "Six":      "سِتَّةٌ",
    "Seven":    "سَبْعَةٌ",
    "Ten":      "عَشَرَةٌ",
    "Hundred":  "مِئَةٌ",
    "Thousand": "أَلْفٌ",
    # Travel
    "Airport":  "مَطَارٌ",
    "Passport": "جَوَازُ سَفَرٍ",
    "Ticket":   "تَذْكِرَةٌ",
    "Hotel":    "فُنْدُقٌ",
    "Bus":      "حَافِلَةٌ",
    "Train":    "قِطَارٌ",
    "Plane":    "طَائِرَةٌ",
    "Map":      "خَرِيطَةٌ",
    # Emotions
    "Happy":    "سَعِيدٌ",
    "Sad":      "حَزِينٌ",
    "Angry":    "غَاضِبٌ",
    "Love":     "حُبٌّ",
    "Fear":     "خَوْفٌ",
    "Hope":     "أَمَلٌ",
    "Smile":    "اِبْتِسَامَةٌ",
    "Patience": "صَبْرٌ",
    # Time & Days
    "Today":     "اَلْيَوْمَ",
    "Tomorrow":  "غَدًا",
    "Yesterday": "أَمْسِ",
    "Monday":    "اَلاِثْنَيْنِ",
    "Friday":    "اَلْجُمْعَةُ",
    "Week":      "أُسْبُوعٌ",
    "Month":     "شَهْرٌ",
    "Year":      "سَنَةٌ",
    "Hour":      "سَاعَةٌ",
    "Minute":    "دَقِيقَةٌ",
}

def update():
    db = SessionLocal()
    updated = 0
    for word in db.query(Word).all():
        if word.english in harakat:
            word.arabic = harakat[word.english]
            updated += 1
    db.commit()
    db.close()
    print(f"Updated {updated} words with full harakat!")

if __name__ == "__main__":
    update()
