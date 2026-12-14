
import logging
import sqlite3

from fastapi import APIRouter, Depends, HTTPException, status

from database import get_db
from schemas import NoteCreate, NoteUpdate, NoteOut

router = APIRouter(prefix="/notes", tags=["Notes"])

logger = logging.getLogger(__name__)


# CREATE - Add a new note
@router.post(
    "/",
    response_model=NoteOut,
    status_code=status.HTTP_201_CREATED
)
def create_note(note: NoteCreate, db: sqlite3.Connection = Depends(get_db)):

    cursor = db.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)",
        (note.title, note.content)
    )

    db.commit()

    note_id = cursor.lastrowid

    logger.info("Created note with ID %s", note_id)

    result = db.execute(
        "SELECT * FROM notes WHERE id = ?",
        (note_id,)
    ).fetchone()

    return dict(result)


# READ - Get all notes
@router.get("/", response_model=list[NoteOut])
def get_notes(db: sqlite3.Connection = Depends(get_db)):

    rows = db.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    return [dict(row) for row in rows]


# READ - Get one note by ID
@router.get("/{note_id}", response_model=NoteOut)
def get_note(note_id: int, db: sqlite3.Connection = Depends(get_db)):

    row = db.execute(
        "SELECT * FROM notes WHERE id = ?",
        (note_id,)
    ).fetchone()

    if row is None:
        logger.warning("Note %s not found", note_id)
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return dict(row)


# UPDATE - Update a note
@router.put("/{note_id}", response_model=NoteOut)
def update_note(
    note_id: int,
    note: NoteUpdate,
    db: sqlite3.Connection = Depends(get_db)
):

    cursor = db.execute(
        """
        UPDATE notes
        SET title = ?, content = ?
        WHERE id = ?
        """,
        (note.title, note.content, note_id)
    )

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.commit()

    logger.info("Updated note with ID %s", note_id)

    row = db.execute(
        "SELECT * FROM notes WHERE id = ?",
        (note_id,)
    ).fetchone()

    return dict(row)


# DELETE - Delete a note
@router.delete("/{note_id}")
def delete_note(note_id: int, db: sqlite3.Connection = Depends(get_db)):

    cursor = db.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )

    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.commit()

    logger.info("Deleted note with ID %s", note_id)

    return {
        "message": "Note deleted successfully",
        "id": note_id
    }
