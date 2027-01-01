
import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "database" / "playforge.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(str(DB_PATH))


def initialize_database():

    with get_connection() as conn:

        conn.execute("""
        CREATE TABLE IF NOT EXISTS generations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            interests TEXT,
            content TEXT,
            latency REAL,
            scores TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            generation_id INTEGER,
            rating INTEGER,
            comments TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(generation_id) REFERENCES generations(id)
        )
        """)

        conn.commit()


def save_generation(title, interests, content, latency, scores):

    with get_connection() as conn:

        cursor = conn.execute("""
        INSERT INTO generations
        (title, interests, content, latency, scores)
        VALUES (?, ?, ?, ?, ?)
        """, (
            title,
            interests,
            json.dumps(content),
            latency,
            json.dumps(scores)
        ))

        conn.commit()

        return cursor.lastrowid


def save_feedback(generation_id, rating, comments):

    with get_connection() as conn:

        conn.execute("""
        INSERT INTO feedback
        (generation_id, rating, comments)
        VALUES (?, ?, ?)
        """, (generation_id, rating, comments))

        conn.commit()


def get_generations():

    with get_connection() as conn:

        return conn.execute("""
        SELECT id, title, interests, latency, scores, created_at
        FROM generations
        ORDER BY id DESC
        """).fetchall()


def get_feedback():

    with get_connection() as conn:

        return conn.execute("""
        SELECT generation_id, rating, comments, created_at
        FROM feedback
        ORDER BY id DESC
        """).fetchall()


def get_generation_by_id(generation_id):

    with get_connection() as conn:

        return conn.execute("""
        SELECT id, title, content, latency, scores
        FROM generations
        WHERE id = ?
        """, (generation_id,)).fetchone()
