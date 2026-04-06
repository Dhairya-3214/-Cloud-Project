from flask import Flask, render_template, request, jsonify, redirect, url_for
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), 'ku_events.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            ku_id TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            semester INTEGER NOT NULL,
            branch TEXT NOT NULL,
            event_name TEXT NOT NULL,
            event_date TEXT NOT NULL,
            event_venue TEXT NOT NULL,
            tshirt_size TEXT,
            dietary_pref TEXT,
            registered_at TEXT NOT NULL,
            payment_status TEXT DEFAULT 'Pending',
            notes TEXT
        )
    ''')
    # Seed some events
    c.execute('''
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date TEXT NOT NULL,
            venue TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            fee INTEGER DEFAULT 0,
            max_seats INTEGER DEFAULT 100
        )
    ''')
    # Insert default events if empty
    c.execute('SELECT COUNT(*) FROM events')
    if c.fetchone()[0] == 0:
        events = [
            ('TechFest 2025 - Hackathon', '2025-09-15', 'Main Auditorium', 'Technical', '24-hour coding marathon. Build innovative solutions!', 200, 150),
            ('Cultural Night - Tarang', '2025-09-20', 'Open Air Theatre', 'Cultural', 'Annual cultural extravaganza with music, dance & drama.', 0, 500),
            ('Sports Meet - Spardha', '2025-10-05', 'University Sports Complex', 'Sports', 'Inter-branch sports competition across 10 disciplines.', 100, 300),
            ('AI/ML Workshop', '2025-09-28', 'CS Lab Block B', 'Workshop', 'Hands-on workshop on Machine Learning with Python.', 300, 60),
            ('Entrepreneurship Summit', '2025-10-12', 'Seminar Hall A', 'Seminar', 'Pitch your startup idea to real investors.', 150, 80),
            ('Photography Contest', '2025-10-18', 'Fine Arts Gallery', 'Creative', 'Theme: "Urban Karnavati" – Submit your best shots.', 50, 100),
            ('Robotics Competition', '2025-11-02', 'Innovation Lab', 'Technical', 'Design and race autonomous bots through obstacle courses.', 250, 40),
            ('Alumni Connect 2025', '2025-11-10', 'Convention Centre', 'Networking', 'Meet industry leaders and KU alumni for mentorship.', 0, 200),
        ]
        c.executemany('INSERT INTO events (name, date, venue, category, description, fee, max_seats) VALUES (?,?,?,?,?,?,?)', events)
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/events')
def get_events():
    conn = get_db()
    events = conn.execute('SELECT * FROM events ORDER BY date').fetchall()
    conn.close()
    return jsonify([dict(e) for e in events])

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    required = ['full_name','ku_id','email','phone','semester','branch','event_name','event_date','event_venue']
    for field in required:
        if not data.get(field):
            return jsonify({'success': False, 'message': f'Missing field: {field}'}), 400

    conn = get_db()
    # Check duplicate
    existing = conn.execute(
        'SELECT id FROM registrations WHERE ku_id=? AND event_name=?',
        (data['ku_id'], data['event_name'])
    ).fetchone()
    if existing:
        conn.close()
        return jsonify({'success': False, 'message': 'You have already registered for this event!'}), 409

    conn.execute('''
        INSERT INTO registrations
        (full_name, ku_id, email, phone, semester, branch, event_name, event_date, event_venue, tshirt_size, dietary_pref, registered_at, payment_status, notes)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    ''', (
        data['full_name'], data['ku_id'], data['email'], data['phone'],
        data['semester'], data['branch'], data['event_name'], data['event_date'],
        data['event_venue'], data.get('tshirt_size',''), data.get('dietary_pref','None'),
        datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 'Confirmed', data.get('notes','')
    ))
    conn.commit()
    reg_id = conn.execute('SELECT last_insert_rowid()').fetchone()[0]
    conn.close()
    return jsonify({'success': True, 'message': 'Registration successful!', 'reg_id': reg_id})

@app.route('/api/registrations')
def get_registrations():
    conn = get_db()
    regs = conn.execute('SELECT * FROM registrations ORDER BY registered_at DESC').fetchall()
    conn.close()
    return jsonify([dict(r) for r in regs])

@app.route('/api/registrations/<ku_id>')
def get_my_registrations(ku_id):
    conn = get_db()
    regs = conn.execute('SELECT * FROM registrations WHERE ku_id=? ORDER BY registered_at DESC', (ku_id,)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in regs])

@app.route('/admin')
def admin():
    return render_template('admin.html')

if __name__ == '__main__':
    init_db()
    print("\n" + "="*55)
    print("  Karnavati University Event Registration System")
    print("="*55)
    print(f"  Database: {DB_PATH}")
    print("  Open browser: http://localhost:5000")
    print("  Admin panel: http://localhost:5000/admin")
    print("="*55 + "\n")
    app.run(debug=True, port=5000)
