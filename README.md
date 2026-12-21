# SHU Transport & Fleet Management System

A Streamlit-based transport management portal for Salim Habib University (SHU).

## Features
- **Student, Driver, and Admin** login portals (passwords stored as SHA-256 hashes, not plain text)
- **Dijkstra-based routing** — shortest time/distance between campus and any stop
- **Pickup-point highlighting** — see exactly where a student boards along the route
- **Multiple pickup points per route** — a driver's corridor can have several distinct pickup
  stops; each student is assigned their own exact stop, not just the route's end destination
- **Live bus tracking (simulated)** — driver manually updates "current location + status";
  students and admin see it live. (No real GPS hardware is wired up here.)
- **Attendance system** — driver marks daily Present/Absent for riders; students see their
  own record; admin can look up attendance by date
- **In-app alerts** — driver can broadcast quick alerts ("Bus is 5 mins away", etc.) to all
  students on their route. Real SMS delivery would need a paid SMS gateway/API key, which
  isn't set up in this environment, so this is an in-app notification instead.
- **Notices & schedule** — admin can publish notices (route-specific or for everyone);
  students/drivers see relevant ones on their dashboard
- **Feedback / complaints** — students can submit feedback about driver/route; admin can
  view and mark them resolved
- **Admin edit & delete** — full edit/delete for student records, driver records, and routes
  (routes in use by a student/driver can't be deleted until reassigned)
- **CSV export** — download all student or driver records as a .csv file
- **Online fee submission simulation**
- **Persistent storage** — everything is saved to JSON files inside a `data/` folder next to
  `app.py`, so data survives app restarts

## Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Default Logins

**Student**
- Roll No: `F25BSE047` | Password: `12345`
- Roll No: `F25BSE052` | Password: `12345`

**Driver**
- Username: `muzammil` | Password: `driver123`

**Admin**
- Username: `admin` | Password: `admin123`

## Notes
- First run creates a `data/` folder with students.json, drivers.json, routes.json,
  custom_edges.json, attendance.json, alerts.json, feedback.json, notices.json, and
  live_status.json.
- If a registration form shows an error, only the invalid field needs fixing — the rest of
  your entered data stays filled in.
- CNIC can be typed with or without dashes; it's stored/displayed as XXXXX-XXXXXXX-X.
- Don't delete the `data/` folder unless you want to reset back to the default demo data.
- Capacity/seat-limit tracking for multiple buses per route was intentionally left out.
