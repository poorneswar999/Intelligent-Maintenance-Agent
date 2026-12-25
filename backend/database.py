"""All MySQL access. Every value is passed as a query parameter."""
from contextlib import contextmanager
from datetime import timezone
from pathlib import Path

import mysql.connector

from config import Config

SCHEMA = Path(__file__).parent / "database" / "schema.sql"
COLUMNS = "id, complaint, category, priority, explanation, status, created_at"


class DatabaseError(Exception):
    pass


@contextmanager
def cursor(use_database=True):
    """Yield a cursor, commit on success, roll back on failure, always close."""
    conn = None
    try:
        options = dict(host=Config.MYSQL_HOST, port=Config.MYSQL_PORT,
                       user=Config.MYSQL_USER, password=Config.MYSQL_PASSWORD,
                       connection_timeout=5, time_zone="+00:00")
        if use_database:
            options["database"] = Config.MYSQL_DATABASE
        conn = mysql.connector.connect(**options)
        cur = conn.cursor(dictionary=True)
        yield cur
        conn.commit()
        cur.close()
    except mysql.connector.Error as exc:
        if conn and conn.is_connected():
            conn.rollback()
        raise DatabaseError(str(exc)) from exc
    finally:
        if conn and conn.is_connected():
            conn.close()


def init_db():
    name = Config.MYSQL_DATABASE
    if not name.replace("_", "").isalnum():  # identifiers cannot be parameters
        raise DatabaseError("Invalid database name")
    sql = SCHEMA.read_text().replace("maintenance_agent_db", name)
    with cursor(use_database=False) as cur:
        for statement in filter(str.strip, sql.split(";")):
            cur.execute(statement)


def _serialise(row):
    if row:
        row["created_at"] = row["created_at"].replace(tzinfo=timezone.utc).isoformat()
    return row


def insert_complaint(complaint, category, priority, explanation, status="Open"):
    with cursor() as cur:
        cur.execute(
            "INSERT INTO maintenance_complaints "
            "(complaint, category, priority, explanation, status) "
            "VALUES (%s, %s, %s, %s, %s)",
            (complaint, category, priority, explanation, status))
        cur.execute(f"SELECT {COLUMNS} FROM maintenance_complaints WHERE id = %s",
                    (cur.lastrowid,))
        return _serialise(cur.fetchone())


def get_complaints():
    with cursor() as cur:
        cur.execute(f"SELECT {COLUMNS} FROM maintenance_complaints ORDER BY id DESC")
        return [_serialise(row) for row in cur.fetchall()]


def get_complaint(complaint_id):
    with cursor() as cur:
        cur.execute(f"SELECT {COLUMNS} FROM maintenance_complaints WHERE id = %s",
                    (complaint_id,))
        return _serialise(cur.fetchone())


def ping():
    with cursor() as cur:
        cur.execute("SELECT 1 FROM maintenance_complaints LIMIT 1")
        cur.fetchall()
