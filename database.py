import sqlite3
import pandas as pd
import hashlib
import random
import string
from datetime import datetime

# ------------------ Utilities ------------------

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def generate_pnr():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

# ------------------ Database Init ------------------

def init_db():
    conn = sqlite3.connect('railway.db', check_same_thread=False)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            phone TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Trains (
            train_id INTEGER PRIMARY KEY AUTOINCREMENT,
            train_no TEXT UNIQUE,
            name TEXT NOT NULL,
            from_station TEXT NOT NULL,
            to_station TEXT NOT NULL,
            total_seats INTEGER,
            ac_seats INTEGER,
            price REAL,
            duration TEXT,
            class_type TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Bookings (
            booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            train_id INTEGER,
            seat_number TEXT,
            pnr TEXT UNIQUE,
            journey_date TEXT,
            booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'confirmed'
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Reviews (
            review_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            train_id INTEGER,
            rating INTEGER,
            review_text TEXT,
            review_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES Users(user_id),
            FOREIGN KEY(train_id) REFERENCES Trains(train_id)
        )
    ''')

    # Demo admin user
    demo_hash = hash_password('123456')
    cursor.execute(
        "INSERT OR IGNORE INTO Users (username, email, password_hash) VALUES (?, ?, ?)",
        ('harshini', 'harshini@test.com', demo_hash)
    )

    # Demo trains
    cursor.execute("SELECT COUNT(*) FROM Trains")
    if cursor.fetchone()[0] == 0:
        trains = [
            ('12601', 'Chennai Mail', 'MAS', 'SBC', 1200, 600, 850.0, '6h30m', '2A/3A'),
            ('12030', 'Shatabdi Express', 'MAS', 'SBC', 600, 300, 1200.0, '5h45m', 'CC'),
            ('12605', 'Palakkad SF Express', 'MAS', 'PGT', 900, 450, 720.0, '11h20m', '2A/3A'),
            ('12609', 'Mysuru Express', 'MAS', 'MYS', 1100, 550, 650.0, '8h15m', '2A/3A'),
            ('22160', 'Mumbai CSMT SF', 'MAS', 'CSMT', 1400, 700, 1500.0, '22h30m', '1A/2A'),
            ('12657', 'MGR Chennai Central', 'MAS', 'AND', 800, 400, 950.0, '13h45m', '2A/3A'),
            ('22625', 'Kerala SF Express', 'MAS', 'ERS', 1000, 500, 1100.0, '15h20m', '2A/3A')
        ]
        cursor.executemany("""
            INSERT INTO Trains
            (train_no, name, from_station, to_station, total_seats, ac_seats, price, duration, class_type)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, trains)

    conn.commit()
    conn.close()

# ------------------ Data Fetch ------------------

def get_trains():
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            rowid AS train_id,
            train_no,
            name,
            from_station,
            to_station,
            total_seats,
            ac_seats,
            price,
            duration,
            class_type
        FROM Trains
        ORDER BY train_no
    """)

    trains = cursor.fetchall()
    conn.close()
    return trains

def get_train_by_id(train_id):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT
            rowid AS train_id,
            train_no,
            name,
            from_station,
            to_station,
            total_seats,
            ac_seats,
            price,
            duration,
            class_type
        FROM Trains
        WHERE rowid = ?
    """, (train_id,))
    
    train = cursor.fetchone()
    conn.close()
    return train

def search_trains(from_station, to_station):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT
            rowid AS train_id,
            train_no,
            name,
            from_station,
            to_station,
            total_seats,
            ac_seats,
            price,
            duration,
            class_type
        FROM Trains
        WHERE from_station = ? AND to_station = ?
        ORDER BY price ASC
    """, (from_station, to_station))
    
    trains = cursor.fetchall()
    conn.close()
    return trains

def get_available_seats(train_id, journey_date):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT total_seats FROM Trains WHERE rowid = ?
    """, (train_id,))
    
    result = cursor.fetchone()
    if not result:
        conn.close()
        return 0
    
    total_seats = result[0]
    
    cursor.execute("""
        SELECT COUNT(*) FROM Bookings
        WHERE train_id = ? AND journey_date = ? AND status = 'confirmed'
    """, (train_id, journey_date))
    
    booked = cursor.fetchone()[0]
    conn.close()
    return max(0, total_seats - booked)

def get_all_stations():
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT DISTINCT from_station FROM Trains
        UNION
        SELECT DISTINCT to_station FROM Trains
        ORDER BY 1
    """)
    
    stations = [row[0] for row in cursor.fetchall()]
    conn.close()
    return stations

def get_train_reviews(train_id):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT r.rating, r.review_text, u.username, r.review_date
        FROM Reviews r
        JOIN Users u ON r.user_id = u.user_id
        WHERE r.train_id = ?
        ORDER BY r.review_date DESC
    """, (train_id,))
    
    reviews = cursor.fetchall()
    conn.close()
    return reviews or []

def add_train_review(user_id, train_id, rating, review_text):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO Reviews (user_id, train_id, rating, review_text, review_date)
            VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
        """, (user_id, train_id, rating, review_text))
        conn.commit()
        conn.close()
        return True
    except:
        conn.close()
        return False

def get_train_stats(train_id):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT 
            COUNT(*) as total_reviews,
            AVG(rating) as avg_rating
        FROM Reviews
        WHERE train_id = ?
    """, (train_id,))
    
    result = cursor.fetchone()
    conn.close()
    
    if result and result[0] > 0:
        return {"total_reviews": result[0], "avg_rating": round(result[1], 1)}
    return {"total_reviews": 0, "avg_rating": 0}

def get_user_bookings(user_id):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    cursor.execute("""
        SELECT booking_id, pnr, seat_number, journey_date, status
        FROM Bookings
        WHERE user_id = ?
        ORDER BY booking_date DESC
    """, (user_id,))
    bookings = cursor.fetchall()
    conn.close()
    return bookings or []

# ------------------ Booking Ops ------------------

def book_seat(user_id, train_id, seat_number, journey_date, passenger_name):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    pnr = generate_pnr()
    cursor.execute("""
        INSERT INTO Bookings (user_id, train_id, seat_number, pnr, journey_date)
        VALUES (?, ?, ?, ?, ?)
    """, (user_id, train_id, seat_number, pnr, str(journey_date)))
    conn.commit()
    conn.close()
    return True, pnr


def delete_booking(booking_id, user_id):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    cursor.execute("""
        DELETE FROM Bookings
        WHERE booking_id = ? AND user_id = ?
    """, (booking_id, user_id))
    deleted = cursor.rowcount
    conn.commit()
    conn.close()
    return deleted > 0


# ------------------ Auth ------------------

def signup(username, email, password, phone=""):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO Users (username, email, password_hash, phone)
            VALUES (?, ?, ?, ?)
        """, (username, email, hash_password(password), phone))
        conn.commit()
        conn.close()
        return True
    except:
        conn.close()
        return False

def login(email, password):
    conn = sqlite3.connect('railway.db')
    cursor = conn.cursor()
    user = cursor.execute("""
        SELECT user_id, username
        FROM Users
        WHERE email = ? AND password_hash = ?
    """, (email, hash_password(password))).fetchone()
    conn.close()
    return user

def is_admin(username):
    return username.lower().strip() == "harshini"

# ------------------ Init Call ------------------

init_db()