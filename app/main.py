from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import engine, Base, get_db
from . import models, schemas
from .ai import ask_ai

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(title="Local AI-Powered CRUD API")


@app.get("/")
def home():
    return {"message": "Local AI CRUD API is running"}


# CREATE a note
@app.post("/notes", response_model=schemas.NoteResponse)
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):
    db_note = models.Note(
        title=note.title,
        content=note.content
    )

    db.add(db_note)
    db.commit()
    db.refresh(db_note)

    return db_note


# READ all notes
@app.get("/notes", response_model=list[schemas.NoteResponse])
def get_notes(db: Session = Depends(get_db)):
    return db.query(models.Note).all()


# READ one note
@app.get("/notes/{note_id}", response_model=schemas.NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    return note


# UPDATE a note
@app.put("/notes/{note_id}", response_model=schemas.NoteResponse)
def update_note(
    note_id: int,
    updated_note: schemas.NoteUpdate,
    db: Session = Depends(get_db)
):
    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    note.title = updated_note.title
    note.content = updated_note.content

    db.commit()
    db.refresh(note)

    return note


# DELETE a note
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if not note:
        raise HTTPException(status_code=404, detail="Note not found")

    db.delete(note)
    db.commit()

    return {"message": "Note deleted successfully"}


# ASK LOCAL AI AND SAVE HISTORY
@app.post("/ai/ask")
def ai_question(
    request: schemas.Question,
    db: Session = Depends(get_db)
):
    try:
        answer = ask_ai(request.question)

        history = models.QAHistory(
            question=request.question,
            answer=answer
        )

        db.add(history)
        db.commit()
        db.refresh(history)

        return {
            "id": history.id,
            "question": history.question,
            "answer": history.answer
        }

    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))


# GET AI QUESTION HISTORY
@app.get("/ai/history", response_model=list[schemas.QAHistoryResponse])
def get_ai_history(db: Session = Depends(get_db)):
    return db.query(models.QAHistory).order_by(
        models.QAHistory.id.desc()
    ).all()
