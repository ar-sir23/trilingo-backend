from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database.db import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_premium = Column(Boolean, default=False)
    streak_days = Column(Integer, default=0)
    total_words_learned = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    progress = relationship("UserProgress", back_populates="user")
    quiz_results = relationship("QuizResult", back_populates="user")

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True)
    name_en = Column(String(100), nullable=False)
    name_ar = Column(String(100), nullable=False)
    name_bn = Column(String(100), nullable=False)
    icon = Column(String(50), nullable=True)
    level = Column(Integer, default=1)
    words = relationship("Word", back_populates="category")

class Word(Base):
    __tablename__ = "words"
    id = Column(Integer, primary_key=True, index=True)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    english = Column(String(200), nullable=False)
    arabic = Column(String(200), nullable=False)
    arabic_romanized = Column(String(200), nullable=True)
    bangla = Column(String(200), nullable=False)
    bangla_romanized = Column(String(200), nullable=True)
    phonetic_en = Column(String(200), nullable=True)
    example_en = Column(Text, nullable=True)
    example_ar = Column(Text, nullable=True)
    example_bn = Column(Text, nullable=True)
    level = Column(Integer, default=1)
    category = relationship("Category", back_populates="words")
    progress = relationship("UserProgress", back_populates="word")

class UserProgress(Base):
    __tablename__ = "user_progress"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    word_id = Column(Integer, ForeignKey("words.id"), nullable=False)
    is_learned = Column(Boolean, default=False)
    review_count = Column(Integer, default=0)
    correct_count = Column(Integer, default=0)
    last_reviewed = Column(DateTime(timezone=True), nullable=True)
    user = relationship("User", back_populates="progress")
    word = relationship("Word", back_populates="progress")

class QuizResult(Base):
    __tablename__ = "quiz_results"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=True)
    score = Column(Integer, nullable=False)
    total = Column(Integer, nullable=False)
    percentage = Column(Float, nullable=False)
    completed_at = Column(DateTime(timezone=True), server_default=func.now())
    user = relationship("User", back_populates="quiz_results")

class Level(Base):
    __tablename__ = "levels"
    id = Column(Integer, primary_key=True, index=True)
    number = Column(Integer, nullable=False)
    name_en = Column(String(100), nullable=False)
    name_ar = Column(String(100), nullable=False)
    name_bn = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    xp_required = Column(Integer, default=0)
    chapters = relationship("Chapter", back_populates="level")

class Chapter(Base):
    __tablename__ = "chapters"
    id = Column(Integer, primary_key=True, index=True)
    level_id = Column(Integer, ForeignKey("levels.id"), nullable=False)
    number = Column(Integer, nullable=False)
    title_en = Column(String(200), nullable=False)
    title_ar = Column(String(200), nullable=False)
    title_bn = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    xp_reward = Column(Integer, default=150)
    order_index = Column(Integer, default=0)
    level = relationship("Level", back_populates="chapters")
    lessons = relationship("Lesson", back_populates="chapter")
    progress = relationship("ChapterProgress", back_populates="chapter")

class Lesson(Base):
    __tablename__ = "lessons"
    id = Column(Integer, primary_key=True, index=True)
    chapter_id = Column(Integer, ForeignKey("chapters.id"), nullable=False)
    type = Column(String(50), nullable=False)
    order_index = Column(Integer, default=0)
    title_en = Column(String(200), nullable=False)
    xp_reward = Column(Integer, default=50)
    chapter = relationship("Chapter", back_populates="lessons")
    vocab_items = relationship("VocabItem", back_populates="lesson")
    sentences = relationship("Sentence", back_populates="lesson")

class VocabItem(Base):
    __tablename__ = "vocab_items"
    id = Column(Integer, primary_key=True, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=False)
    english = Column(String(200), nullable=False)
    arabic = Column(String(200), nullable=False)
    arabic_harakat = Column(String(200), nullable=False)
    arabic_romanized = Column(String(200), nullable=True)
    bangla = Column(String(200), nullable=False)
    bangla_romanized = Column(String(200), nullable=True)
    phonetic_en = Column(String(200), nullable=True)
    order_index = Column(Integer, default=0)
    lesson = relationship("Lesson", back_populates="vocab_items")

class Sentence(Base):
    __tablename__ = "sentences"
    id = Column(Integer, primary_key=True, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=False)
    english = Column(String(500), nullable=False)
    arabic = Column(String(500), nullable=False)
    arabic_harakat = Column(String(500), nullable=False)
    arabic_romanized = Column(String(500), nullable=True)
    bangla = Column(String(500), nullable=False)
    bangla_romanized = Column(String(500), nullable=True)
    order_index = Column(Integer, default=0)
    lesson = relationship("Lesson", back_populates="sentences")

class ChapterProgress(Base):
    __tablename__ = "chapter_progress"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    chapter_id = Column(Integer, ForeignKey("chapters.id"), nullable=False)
    vocab_done = Column(Boolean, default=False)
    sentences_done = Column(Boolean, default=False)
    pronunciation_done = Column(Boolean, default=False)
    quiz_done = Column(Boolean, default=False)
    quiz_score = Column(Integer, default=0)
    xp_earned = Column(Integer, default=0)
    completed = Column(Boolean, default=False)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    chapter = relationship("Chapter", back_populates="progress")

class UserXP(Base):
    __tablename__ = "user_xp"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)
    total_xp = Column(Integer, default=0)
    current_level = Column(Integer, default=1)
    streak_days = Column(Integer, default=0)
    last_activity = Column(DateTime(timezone=True), nullable=True)
