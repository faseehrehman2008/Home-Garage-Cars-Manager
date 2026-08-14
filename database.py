import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("garage.db")


def connect():
    return sqlite3.connect(DB_PATH)


def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS vehicles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vehicle TEXT NOT NULL,
                mileage REAL NOT NULL,
                last_service TEXT,
                next_service TEXT
            )
        """)
        conn.commit()


def get_vehicles():
    with connect() as conn:
        return conn.execute("""
            SELECT id, vehicle, mileage, last_service, next_service
            FROM vehicles
            ORDER BY id DESC
        """).fetchall()


def add_vehicle(vehicle, mileage, last_service, next_service):
    with connect() as conn:
        conn.execute("""
            INSERT INTO vehicles
            (vehicle, mileage, last_service, next_service)
            VALUES (?, ?, ?, ?)
        """, (
            vehicle,
            mileage,
            last_service,
            next_service
        ))
        conn.commit()


def update_vehicle(
    vehicle_id,
    vehicle,
    mileage,
    last_service,
    next_service
):
    with connect() as conn:
        conn.execute("""
            UPDATE vehicles
            SET vehicle = ?,
                mileage = ?,
                last_service = ?,
                next_service = ?
            WHERE id = ?
        """, (
            vehicle,
            mileage,
            last_service,
            next_service,
            vehicle_id
        ))
        conn.commit()


def delete_vehicle(vehicle_id):
    with connect() as conn:
        conn.execute(
            "DELETE FROM vehicles WHERE id = ?",
            (vehicle_id,)
        )
        conn.commit()