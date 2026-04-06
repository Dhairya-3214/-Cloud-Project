# Karnavati University — Event Registration System
## Assessment Project | Web Application with SQLite Database

---

## HOW TO RUN

### Windows
1. Double-click `START_HERE.bat`
2. Open browser → http://localhost:5000

### Mac / Linux
```bash
chmod +x start.sh
./start.sh
```
Or manually:
```bash
pip install flask
python app.py
```

---

## PROJECT STRUCTURE

```
ku_events/
├── app.py              ← Flask backend + SQLite DB logic
├── ku_events.db        ← SQLite database (auto-created on first run)
├── templates/
│   ├── index.html      ← Main registration portal
│   └── admin.html      ← Admin dashboard (view all records)
├── START_HERE.bat      ← Windows launcher
├── start.sh            ← Mac/Linux launcher
└── README.md           ← This file
```

---

## DATABASE

- **File:** `ku_events.db` (created in same folder as app.py)
- **Type:** SQLite — no server needed, file stored on your PC
- **View with:** DB Browser for SQLite (free) → https://sqlitebrowser.org

### Tables
| Table | Purpose |
|-------|---------|
| `registrations` | All student event registrations |
| `events` | Event catalogue |

### registrations columns
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Auto-increment primary key |
| full_name | TEXT | Student full name |
| ku_id | TEXT | KU Student ID (e.g. KU22CS0123) |
| email | TEXT | Email address |
| phone | TEXT | Mobile number |
| semester | INTEGER | Current semester (1–8) |
| branch | TEXT | Branch / program |
| event_name | TEXT | Event registered for |
| event_date | TEXT | Event date |
| event_venue | TEXT | Venue |
| tshirt_size | TEXT | T-shirt size (optional) |
| dietary_pref | TEXT | Dietary preference |
| registered_at | TEXT | Timestamp of registration |
| payment_status | TEXT | Confirmed / Pending |
| notes | TEXT | Additional notes |

---

## FEATURES
- Browse 8 pre-loaded events
- Register with: Name, KU ID, Semester, Branch, Email, Phone
- Duplicate registration prevention
- Admin panel with full database view
- CSV export
- Search & filter registrations
- Responsive design

---

## REQUIREMENTS
- Python 3.8+
- Flask (`pip install flask`)
