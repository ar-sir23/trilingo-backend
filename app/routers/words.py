from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from sqlalchemy.sql.expression import func
from typing import Optional
from app.database.db import get_db
from app.models.models import Word, Category, UserProgress, User
from app.schemas.schemas import ProgressUpdate
from app.routers.auth_utils import get_current_user
from datetime import datetime
from gtts import gTTS
import io

router = APIRouter(prefix="/api", tags=["Words"])

@router.get("/tts/speak")
def tts_speak(text: str, lang: str = "en"):
    try:
        lang_code = {"ar": "ar", "bn": "bn", "en": "en"}.get(lang, "en")
        tts = gTTS(text=text, lang=lang_code, slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return StreamingResponse(buf, media_type="audio/mpeg",
            headers={"Cache-Control": "no-cache", "Access-Control-Allow-Origin": "*"})
    except Exception as e:
        return {"error": str(e)}

@router.get("/categories")
def get_categories(db: Session = Depends(get_db)):
    cats = db.query(Category).all()
    return [{
        "id": c.id, "name_en": c.name_en, "name_ar": c.name_ar,
        "name_bn": c.name_bn, "icon": c.icon, "level": c.level,
        "word_count": db.query(Word).filter(Word.category_id == c.id).count()
    } for c in cats]

@router.get("/words")
def get_words(category_id: Optional[int]=None, limit: int=20, offset: int=0,
              db: Session=Depends(get_db), current_user: User=Depends(get_current_user)):
    query = db.query(Word)
    if category_id:
        query = query.filter(Word.category_id == category_id)
    words = query.offset(offset).limit(limit).all()
    result = []
    for w in words:
        p = db.query(UserProgress).filter(
            UserProgress.user_id==current_user.id,
            UserProgress.word_id==w.id
        ).first()
        result.append({
            "id": w.id, "category_id": w.category_id,
            "english": w.english, "arabic": w.arabic,
            "arabic_romanized": w.arabic_romanized,
            "bangla": w.bangla, "bangla_romanized": w.bangla_romanized,
            "phonetic_en": w.phonetic_en, "example_en": w.example_en,
            "example_ar": w.example_ar, "example_bn": w.example_bn,
            "level": w.level, "is_learned": p.is_learned if p else False
        })
    return result

@router.get("/words/quiz")
def get_quiz_words(category_id: Optional[int]=None, count: int=10,
                   db: Session=Depends(get_db), current_user: User=Depends(get_current_user)):
    query = db.query(Word)
    if category_id:
        query = query.filter(Word.category_id == category_id)
    return [{
        "id": w.id, "english": w.english, "arabic": w.arabic,
        "arabic_romanized": w.arabic_romanized, "bangla": w.bangla,
        "bangla_romanized": w.bangla_romanized, "phonetic_en": w.phonetic_en,
        "category_id": w.category_id, "level": w.level, "is_learned": False,
        "example_en": w.example_en, "example_ar": w.example_ar,
        "example_bn": w.example_bn
    } for w in query.order_by(func.random()).limit(count).all()]

@router.post("/progress")
def update_progress(payload: ProgressUpdate, db: Session=Depends(get_db),
                    current_user: User=Depends(get_current_user)):
    p = db.query(UserProgress).filter(
        UserProgress.user_id==current_user.id,
        UserProgress.word_id==payload.word_id
    ).first()
    if not p:
        p = UserProgress(user_id=current_user.id, word_id=payload.word_id)
        db.add(p)
    p.is_learned = payload.is_learned
    p.review_count += 1
    if payload.correct:
        p.correct_count += 1
    p.last_reviewed = datetime.utcnow()
    db.commit()
    return {"message": "Progress updated"}

@router.get("/stats")
def get_stats(db: Session=Depends(get_db), current_user: User=Depends(get_current_user)):
    learned = db.query(UserProgress).filter(
        UserProgress.user_id==current_user.id,
        UserProgress.is_learned==True
    ).count()
    return {
        "words_learned": learned,
        "streak_days": current_user.streak_days,
        "total_words": db.query(Word).count(),
        "words_reviewed": db.query(UserProgress).filter(
            UserProgress.user_id==current_user.id).count()
    }
