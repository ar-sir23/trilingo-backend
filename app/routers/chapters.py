from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.models.models import Level, Chapter, Lesson, VocabItem, Sentence, ChapterProgress, User, UserXP
from app.routers.auth_utils import get_current_user

router = APIRouter(prefix="/api/chapters", tags=["Chapters"])

@router.get("/levels")
def get_levels(db: Session = Depends(get_db)):
    levels = db.query(Level).order_by(Level.number).all()
    return [{"id":l.id,"number":l.number,"name_en":l.name_en,
             "name_ar":l.name_ar,"name_bn":l.name_bn,
             "description":l.description,"xp_required":l.xp_required,
             "chapter_count":db.query(Chapter).filter(Chapter.level_id==l.id).count()}
            for l in levels]

@router.get("/level/{level_id}")
def get_chapters(level_id: int, db: Session=Depends(get_db),
                 current_user: User=Depends(get_current_user)):
    chapters = db.query(Chapter).filter(
        Chapter.level_id==level_id).order_by(Chapter.order_index).all()
    result = []
    for i, c in enumerate(chapters):
        prog = db.query(ChapterProgress).filter(
            ChapterProgress.user_id==current_user.id,
            ChapterProgress.chapter_id==c.id).first()
        prev_done = True if i == 0 else (
            db.query(ChapterProgress).filter(
                ChapterProgress.user_id==current_user.id,
                ChapterProgress.chapter_id==chapters[i-1].id,
                ChapterProgress.completed==True).first() is not None)
        result.append({
            "id":c.id,"number":c.number,"title_en":c.title_en,
            "title_ar":c.title_ar,"title_bn":c.title_bn,
            "description":c.description,"xp_reward":c.xp_reward,
            "locked": not prev_done,
            "completed": prog.completed if prog else False,
            "vocab_done": prog.vocab_done if prog else False,
            "sentences_done": prog.sentences_done if prog else False,
            "pronunciation_done": prog.pronunciation_done if prog else False,
            "quiz_done": prog.quiz_done if prog else False,
            "quiz_score": prog.quiz_score if prog else 0,
            "xp_earned": prog.xp_earned if prog else 0,
            "progress_pct": (
                (1 if prog and prog.vocab_done else 0) +
                (1 if prog and prog.sentences_done else 0) +
                (1 if prog and prog.pronunciation_done else 0) +
                (1 if prog and prog.quiz_done else 0)
            ) * 25 if prog else 0
        })
    return result

@router.get("/{chapter_id}/vocab")
def get_vocab(chapter_id: int, db: Session=Depends(get_db),
              current_user: User=Depends(get_current_user)):
    lesson = db.query(Lesson).filter(
        Lesson.chapter_id==chapter_id, Lesson.type=="vocabulary").first()
    if not lesson:
        return []
    items = db.query(VocabItem).filter(
        VocabItem.lesson_id==lesson.id).order_by(VocabItem.order_index).all()
    return [{"id":v.id,"english":v.english,"arabic":v.arabic,
             "arabic_harakat":v.arabic_harakat,
             "arabic_romanized":v.arabic_romanized,
             "bangla":v.bangla,"bangla_romanized":v.bangla_romanized,
             "phonetic_en":v.phonetic_en} for v in items]

@router.get("/{chapter_id}/sentences")
def get_sentences(chapter_id: int, db: Session=Depends(get_db),
                  current_user: User=Depends(get_current_user)):
    lesson = db.query(Lesson).filter(
        Lesson.chapter_id==chapter_id, Lesson.type=="sentences").first()
    if not lesson:
        return []
    sents = db.query(Sentence).filter(
        Sentence.lesson_id==lesson.id).order_by(Sentence.order_index).all()
    return [{"id":s.id,"english":s.english,"arabic":s.arabic,
             "arabic_harakat":s.arabic_harakat,
             "arabic_romanized":s.arabic_romanized,
             "bangla":s.bangla,"bangla_romanized":s.bangla_romanized} for s in sents]

@router.post("/{chapter_id}/complete/{lesson_type}")
def complete_lesson(chapter_id: int, lesson_type: str, quiz_score: int=0,
                    db: Session=Depends(get_db),
                    current_user: User=Depends(get_current_user)):
    from datetime import datetime
    prog = db.query(ChapterProgress).filter(
        ChapterProgress.user_id==current_user.id,
        ChapterProgress.chapter_id==chapter_id).first()
    if not prog:
        prog = ChapterProgress(user_id=current_user.id, chapter_id=chapter_id)
        db.add(prog)
    xp = 0
    if lesson_type == "vocabulary" and not prog.vocab_done:
        prog.vocab_done = True; xp = 50
    elif lesson_type == "sentences" and not prog.sentences_done:
        prog.sentences_done = True; xp = 50
    elif lesson_type == "pronunciation" and not prog.pronunciation_done:
        prog.pronunciation_done = True; xp = 50
    elif lesson_type == "quiz" and not prog.quiz_done:
        prog.quiz_done = True
        prog.quiz_score = quiz_score
        xp = 150 if quiz_score == 100 else 100 if quiz_score >= 70 else 0
    prog.xp_earned += xp
    if prog.vocab_done and prog.sentences_done and prog.pronunciation_done and prog.quiz_done:
        prog.completed = True
        prog.completed_at = datetime.utcnow()
    xp_rec = db.query(UserXP).filter(UserXP.user_id==current_user.id).first()
    if not xp_rec:
        xp_rec = UserXP(user_id=current_user.id)
        db.add(xp_rec)
    xp_rec.total_xp += xp
    xp_rec.last_activity = datetime.utcnow()
    db.commit()
    return {"message":"Progress saved","xp_earned":xp,"total_xp":xp_rec.total_xp}

@router.get("/xp/me")
def get_my_xp(db: Session=Depends(get_db),
              current_user: User=Depends(get_current_user)):
    xp = db.query(UserXP).filter(UserXP.user_id==current_user.id).first()
    completed = db.query(ChapterProgress).filter(
        ChapterProgress.user_id==current_user.id,
        ChapterProgress.completed==True).count()
    return {"total_xp": xp.total_xp if xp else 0,
            "current_level": xp.current_level if xp else 1,
            "streak_days": xp.streak_days if xp else 0,
            "chapters_completed": completed}
