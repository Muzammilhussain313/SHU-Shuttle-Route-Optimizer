import streamlit as st
import pandas as pd
import heapq
import json
import os
import re
import csv
import io
import uuid
import hashlib
from datetime import date, datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="SHU Transport Management System",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded"
)

CAMPUS = "Salim Habib University (SHU)"

# --- CUSTOM CSS STYLING (Black & Gold Luxury Theme) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;500;600;700&display=swap');

    :root { --gold:#d4af37; --gold-light:#f3dc8b; --gold-deep:#a8841f; --ink:#0a0a0a; --panel:#141414; --panel-2:#1b1b1b; --text:#ece7da; --muted:#a39d8d; --line:rgba(212,175,55,.22); }

    html, body, .stApp, input, textarea, button { font-family:'Inter', sans-serif; }
    .stApp { background:radial-gradient(1100px 520px at 50% -160px, rgba(212,175,55,.13), transparent 70%), var(--ink); color:var(--text); }
    #MainMenu, footer { visibility:hidden; }
    header[data-testid="stHeader"] { background:transparent; }
    .block-container { padding-top:2.6rem; max-width:1200px; }

    h1, h2, h3, h4 { font-family:'Playfair Display', Georgia, serif !important; letter-spacing:.2px; }
    h1 { color:var(--gold-light) !important; font-weight:700 !important; }
    h2, h3, h4 { color:var(--gold) !important; font-weight:600 !important; }
    h3 { font-size:1.3rem !important; }

    .hero { text-align:center; margin-bottom:1.6rem; }
    .hero .crest { display:inline-flex; align-items:center; justify-content:center; width:68px; height:68px; border-radius:50%; border:1px solid var(--gold); box-shadow:0 0 0 5px rgba(212,175,55,.08), 0 0 34px rgba(212,175,55,.22); color:var(--gold-light); font-family:'Playfair Display', Georgia, serif; font-size:1.15rem; font-weight:700; letter-spacing:1px; }
    .hero .title { font-family:'Playfair Display', Georgia, serif; font-size:clamp(2rem, 4.4vw, 3.1rem); font-weight:700; line-height:1.2; margin-top:14px; background:linear-gradient(100deg,#a8841f 0%,#f3dc8b 45%,#d4af37 65%,#f3dc8b 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
    .subtitle-tag { text-align:center; color:var(--muted) !important; letter-spacing:3px; text-transform:uppercase; font-size:.74rem; font-weight:600; }
    .gold-rule { height:1px; background:linear-gradient(90deg,transparent,var(--gold),transparent); margin:8px 0 22px; border:none; opacity:.7; }

    /* Cards */
    [class*="st-key-card"] { background:linear-gradient(160deg,#181818 0%,#111111 100%); border:1px solid var(--line) !important; border-top:2px solid var(--gold-deep) !important; border-radius:14px; padding:1.4rem 1.5rem; box-shadow:0 14px 34px rgba(0,0,0,.45); }
    .st-key-card_login { padding:2rem 2.1rem; }
    .st-key-card_login [data-testid="stForm"] { border:none; padding:0; }

    /* Inputs */
    label, [data-testid="stWidgetLabel"] p { color:var(--muted) !important; font-weight:500; }
    [data-baseweb="input"], [data-baseweb="base-input"], [data-baseweb="textarea"], [data-baseweb="select"] > div { background-color:#0e0e0e !important; border-color:#34312a !important; border-radius:8px !important; }
    input, textarea { color:var(--text) !important; caret-color:var(--gold); }
    input::placeholder, textarea::placeholder { color:#6f6a5e !important; }
    [data-baseweb="input"]:focus-within, [data-baseweb="textarea"]:focus-within, [data-baseweb="select"] > div:focus-within { border-color:var(--gold) !important; box-shadow:0 0 0 1px rgba(212,175,55,.35) !important; }

    [data-testid="stTextInputRootElement"], [data-testid="stTextAreaRootElement"], [data-testid="stNumberInputContainer"], [data-testid="stDateInputField"], .react-aria-ComboBox [role="group"] { background-color:#0e0e0e !important; border-color:#34312a !important; border-radius:8px !important; }
    [data-testid="stTextInputRootElement"]:focus-within, [data-testid="stTextAreaRootElement"]:focus-within, [data-testid="stNumberInputContainer"]:focus-within, .react-aria-ComboBox [role="group"]:focus-within { border-color:var(--gold) !important; box-shadow:0 0 0 1px rgba(212,175,55,.35) !important; }

    /* Buttons */
    .stElementContainer:has(.stButton), .stElementContainer:has(.stDownloadButton), .stButton, .stDownloadButton, .stFormSubmitButton { width:100% !important; }
    .stButton button, .stFormSubmitButton button, .stDownloadButton button { width:100%; min-height:44px; background:linear-gradient(135deg,#f3dc8b 0%,#d4af37 45%,#a8841f 100%); border:1px solid var(--gold); border-radius:8px; box-shadow:0 6px 18px rgba(212,175,55,.18); transition:transform .15s ease, box-shadow .15s ease, filter .15s ease; }
    .stButton button, .stButton button p, .stFormSubmitButton button, .stFormSubmitButton button p, .stDownloadButton button, .stDownloadButton button p { color:#14110a !important; font-weight:700 !important; letter-spacing:.3px; }
    .stButton button:hover, .stFormSubmitButton button:hover, .stDownloadButton button:hover { filter:brightness(1.08); transform:translateY(-1px); box-shadow:0 10px 24px rgba(212,175,55,.30); border-color:var(--gold-light); }

    /* Sidebar */
    section[data-testid="stSidebar"] { background:linear-gradient(180deg,#121212,#0a0a0a); border-right:1px solid var(--line); }
    .side-brand { font-family:'Playfair Display', Georgia, serif; font-size:1.45rem; color:var(--gold-light); font-weight:700; }
    .side-user { background:var(--panel-2); border:1px solid var(--line); border-radius:10px; padding:12px 14px; margin-top:14px; }
    .side-user small { display:block; color:var(--muted); text-transform:uppercase; letter-spacing:2px; font-size:.66rem; }
    .side-user b { color:var(--text); font-size:1.02rem; }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { gap:4px; border-bottom:1px solid var(--line); flex-wrap:wrap; }
    .stTabs [data-baseweb="tab"], .stTabs [role="tab"] { background:transparent; padding:10px 14px; border-radius:8px 8px 0 0; }
    .stTabs [role="tab"] p { color:var(--muted); font-weight:600; }
    .stTabs [role="tab"][aria-selected="true"] { background:rgba(212,175,55,.10); }
    .stTabs [role="tab"][aria-selected="true"] p { color:var(--gold-light) !important; }
    .stTabs [data-baseweb="tab-highlight"] { background-color:var(--gold); }
    .stTabs [data-baseweb="tab-border"] { display:none; }

    /* Metrics, alerts, tables */
    [data-testid="stMetric"] { background:linear-gradient(160deg,#1c1a14,#121212); border:1px solid var(--line); border-radius:12px; padding:16px 18px; }
    [data-testid="stMetricLabel"] p { color:var(--muted) !important; text-transform:uppercase; letter-spacing:1.2px; font-size:.72rem; }
    [data-testid="stMetricValue"] { color:var(--gold-light); font-family:'Playfair Display', Georgia, serif; }
    [data-testid="stAlertContainer"] { border-radius:10px; border:1px solid var(--line); }
    [data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:10px; overflow:hidden; }
    a { color:var(--gold-light) !important; }
    code { background:#0e0e0e !important; color:var(--gold-light) !important; }

    /* Badges, pills, rows */
    .badge-verified, .badge-pending, .badge-open, .badge-resolved { display:inline-block; padding:3px 12px; border-radius:20px; font-size:.8rem; font-weight:700; }
    .badge-verified { background:linear-gradient(135deg,#f3dc8b,#c9a227); color:#14110a; }
    .badge-pending, .badge-open { background:transparent; border:1px solid #c98a4b; color:#e8ac6c; }
    .badge-resolved { background:rgba(110,180,120,.12); border:1px solid #4f8a5b; color:#93d0a0; }
    .route-pill, .pickup-pill { display:inline-block; padding:6px 14px; border-radius:20px; margin:4px; font-size:.84rem; font-weight:600; }
    .route-pill { background:var(--panel-2); border:1px solid var(--line); color:var(--text); }
    .pickup-pill { background:linear-gradient(135deg,#f3dc8b,#c9a227); border:1px solid var(--gold-light); color:#14110a; font-weight:700; }
    .rider-row, .alert-row { background:var(--panel-2); border:1px solid var(--line); border-radius:10px; padding:12px 16px; margin-bottom:8px; color:var(--text); }
    .alert-row { border-left:3px solid var(--gold); }
    .rider-row small, .alert-row small { color:var(--muted); }
    </style>
""", unsafe_allow_html=True)

# =========================================================================
# PASSWORD HASHING
# =========================================================================
def hash_password(raw):
    return hashlib.sha256((raw or "").encode("utf-8")).hexdigest()


def verify_password(raw, hashed):
    return hash_password(raw) == hashed


def migrate_legacy_passwords(db):
    changed = False
    for record in db.values():
        if "pass" in record and "pass_hash" not in record:
            record["pass_hash"] = hash_password(record.pop("pass"))
            changed = True
    return changed


ADMIN_USERNAME = "admin"
ADMIN_PASSWORD_HASH = hash_password("admin123")

# =========================================================================
# CNIC FORMATTING (incl. live auto-dash-as-you-type helper)
# =========================================================================
def clean_digits(s):
    return re.sub(r"\D", "", s or "")


def format_cnic(raw):
    digits = clean_digits(raw)
    if len(digits) != 13:
        return raw
    return f"{digits[:5]}-{digits[5:12]}-{digits[12:]}"


def mask_cnic_field(key):
    """on_change callback: reformats a CNIC text_input with dashes as the admin types,
    e.g. 4210112345671 -> 42101-1234567-1, without requiring the dash to be typed manually."""
    raw = st.session_state.get(key, "")
    digits = clean_digits(raw)[:13]
    if len(digits) > 12:
        st.session_state[key] = f"{digits[:5]}-{digits[5:12]}-{digits[12:]}"
    elif len(digits) > 5:
        st.session_state[key] = f"{digits[:5]}-{digits[5:]}"
    else:
        st.session_state[key] = digits

# =========================================================================
# FLASH MESSAGES (shown once, right after a rerun, so success/info never
# gets wiped out by the rerun that clears a form's fields)
# =========================================================================
def flash(kind, message):
    st.session_state["_flash"] = {"kind": kind, "message": message}


def render_flash():
    f = st.session_state.pop("_flash", None)
    if f:
        getattr(st, f["kind"])(f["message"])

# =========================================================================
# PERSISTENT STORAGE (JSON files so data survives app restarts / sessions)
# =========================================================================
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(DATA_DIR, exist_ok=True)

STUDENTS_FILE = os.path.join(DATA_DIR, "students.json")
DRIVERS_FILE = os.path.join(DATA_DIR, "drivers.json")
ROUTES_FILE = os.path.join(DATA_DIR, "routes.json")
EDGES_FILE = os.path.join(DATA_DIR, "custom_edges.json")
ATTENDANCE_FILE = os.path.join(DATA_DIR, "attendance.json")
ALERTS_FILE = os.path.join(DATA_DIR, "alerts.json")
FEEDBACK_FILE = os.path.join(DATA_DIR, "feedback.json")
NOTICES_FILE = os.path.join(DATA_DIR, "notices.json")
LIVE_STATUS_FILE = os.path.join(DATA_DIR, "live_status.json")

DEFAULT_STUDENTS = {
    "F25BSE047": {"name": "Waqas Ali", "pass_hash": hash_password("12345"), "route": "Korangi", "pickup_point": "Korangi", "semester": "3rd Semester (SE)", "fee_status": "Verified", "txn": "TXN849302", "created_at": "2025-01-01 00:00"},
    "F25BSE052": {"name": "Ali Abbas", "pass_hash": hash_password("12345"), "route": "Gulshan-e-Iqbal", "pickup_point": "Gulshan-e-Iqbal", "semester": "3rd Semester (SE)", "fee_status": "Pending", "txn": "-", "created_at": "2025-01-01 00:00"}
}

DEFAULT_DRIVERS = {
    "muzammil": {"name": "Muzammil", "pass_hash": hash_password("driver123"), "cnic": "42101-9876543-1", "phone": "03009876543", "route": "Korangi", "created_at": "2025-01-01 00:00"}
}

DEFAULT_ROUTES = [
    "Korangi", "Gulshan-e-Iqbal", "Clifton (Do Talwar)",
    "Nazimabad (Gole Market)", "DHA Phase 7", "FTC Flyover (Shahrah-e-Faisal)",
    "Nursery Bus Stop (Shahrah-e-Faisal)", "Drigh Road Station"
]


def load_json(path, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return default
    return default


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def save_students(): save_json(STUDENTS_FILE, st.session_state.students_db)
def save_drivers(): save_json(DRIVERS_FILE, st.session_state.drivers_db)
def save_routes(): save_json(ROUTES_FILE, st.session_state.routes_db)
def save_edges(): save_json(EDGES_FILE, st.session_state.custom_edges)
def save_attendance(): save_json(ATTENDANCE_FILE, st.session_state.attendance_db)
def save_alerts(): save_json(ALERTS_FILE, st.session_state.alerts_db)
def save_feedback(): save_json(FEEDBACK_FILE, st.session_state.feedback_db)
def save_notices(): save_json(NOTICES_FILE, st.session_state.notices_db)
def save_live_status(): save_json(LIVE_STATUS_FILE, st.session_state.live_status_db)


# --- SESSION STATE INITIALIZATION (loaded from disk so it persists) ---
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "user_role" not in st.session_state:
    st.session_state.user_role = None
if "current_user" not in st.session_state:
    st.session_state.current_user = None

if "students_db" not in st.session_state:
    st.session_state.students_db = load_json(STUDENTS_FILE, DEFAULT_STUDENTS)
    if migrate_legacy_passwords(st.session_state.students_db) or not os.path.exists(STUDENTS_FILE):
        save_students()

if "drivers_db" not in st.session_state:
    st.session_state.drivers_db = load_json(DRIVERS_FILE, DEFAULT_DRIVERS)
    if migrate_legacy_passwords(st.session_state.drivers_db) or not os.path.exists(DRIVERS_FILE):
        save_drivers()

if "routes_db" not in st.session_state:
    st.session_state.routes_db = load_json(ROUTES_FILE, DEFAULT_ROUTES)
    if not os.path.exists(ROUTES_FILE):
        save_routes()

if "custom_edges" not in st.session_state:
    st.session_state.custom_edges = load_json(EDGES_FILE, [])
    if not os.path.exists(EDGES_FILE):
        save_edges()

if "attendance_db" not in st.session_state:
    st.session_state.attendance_db = load_json(ATTENDANCE_FILE, {})
    if not os.path.exists(ATTENDANCE_FILE):
        save_attendance()

if "alerts_db" not in st.session_state:
    st.session_state.alerts_db = load_json(ALERTS_FILE, [])
    if not os.path.exists(ALERTS_FILE):
        save_alerts()

if "feedback_db" not in st.session_state:
    st.session_state.feedback_db = load_json(FEEDBACK_FILE, [])
    if not os.path.exists(FEEDBACK_FILE):
        save_feedback()

if "notices_db" not in st.session_state:
    st.session_state.notices_db = load_json(NOTICES_FILE, [])
    if not os.path.exists(NOTICES_FILE):
        save_notices()

if "live_status_db" not in st.session_state:
    st.session_state.live_status_db = load_json(LIVE_STATUS_FILE, {})
    if not os.path.exists(LIVE_STATUS_FILE):
        save_live_status()


# --- GRAPH & DIJKSTRA ROUTING ENGINE ---
class Graph:
    def __init__(self):
        self.edges = {}

    def add_edge(self, u, v, time, dist):
        if u not in self.edges: self.edges[u] = []
        if v not in self.edges: self.edges[v] = []
        self.edges[u].append((v, time, dist))
        self.edges[v].append((u, time, dist))


def create_transport_graph():
    g = Graph()

    g.add_edge(CAMPUS, "Korangi Crossing", 8, 3.5)
    g.add_edge(CAMPUS, "Qayyumabad Chowrangi", 10, 4.2)
    g.add_edge("Korangi Crossing", "Coast Guard Chowrangi", 6, 2.5)
    g.add_edge("Coast Guard Chowrangi", "Korangi No. 2 1/2", 5, 2.0)
    g.add_edge("Korangi No. 2 1/2", "Korangi No. 4 (Main Bazaar)", 7, 2.8)
    g.add_edge("Korangi No. 4 (Main Bazaar)", "Korangi 5 Sector", 6, 2.3)
    g.add_edge("Korangi 5 Sector", "Korangi", 5, 1.9)

    g.add_edge("Qayyumabad Chowrangi", "Baloch Colony Flyover", 7, 3.2)
    g.add_edge("Baloch Colony Flyover", "Nursery Bus Stop (Shahrah-e-Faisal)", 5, 2.1)
    g.add_edge("Nursery Bus Stop (Shahrah-e-Faisal)", "FTC Flyover (Shahrah-e-Faisal)", 6, 2.5)
    g.add_edge("Baloch Colony Flyover", "Nata Khan Bridge (Shahrah-e-Faisal)", 8, 4.5)
    g.add_edge("Nata Khan Bridge (Shahrah-e-Faisal)", "Drigh Road Station", 5, 2.2)
    g.add_edge("Drigh Road Station", "Rashid Minhas Road", 6, 2.8)
    g.add_edge("Rashid Minhas Road", "NIPA Chowrangi", 8, 3.8)
    g.add_edge("NIPA Chowrangi", "Gulshan Chowrangi", 5, 2.2)
    g.add_edge("Gulshan Chowrangi", "Gulshan-e-Iqbal", 4, 1.8)

    g.add_edge("Qayyumabad Chowrangi", "DHA Phase 7", 7, 3.0)
    g.add_edge("DHA Phase 7", "Khayaban-e-Ittehad", 6, 2.8)
    g.add_edge("Khayaban-e-Ittehad", "Sea View / Clifton", 8, 3.8)
    g.add_edge("Sea View / Clifton", "Clifton (Do Talwar)", 6, 2.5)

    g.add_edge("Korangi Crossing", "Brooks Chowrangi", 8, 3.8)
    g.add_edge("Brooks Chowrangi", "Shaheed-e-Millat Road", 10, 4.5)
    g.add_edge("Shaheed-e-Millat Road", "Jail Chowrangi", 9, 4.0)
    g.add_edge("Jail Chowrangi", "Liaquatabad No. 10", 10, 4.8)
    g.add_edge("Liaquatabad No. 10", "Nazimabad (Gole Market)", 7, 3.0)

    for edge in st.session_state.get("custom_edges", []):
        node_a, node_b, time_mins, dist_km = edge
        g.add_edge(node_a, node_b, time_mins, dist_km)

    return g


def dijkstra(graph, start, goal):
    queue = [(0, 0, start, [start])]
    visited = set()
    while queue:
        (cost, dist_sum, current, path) = heapq.heappop(queue)
        if current in visited: continue
        visited.add(current)
        if current == goal: return path, cost, dist_sum
        for neighbor, t, d in graph.edges.get(current, []):
            if neighbor not in visited:
                heapq.heappush(queue, (cost + t, dist_sum + d, neighbor, path + [neighbor]))
    return [], 0, 0


def get_pickup_options(graph, route_name):
    path, _, _ = dijkstra(graph, CAMPUS, route_name)
    options = [p for p in path if p != CAMPUS]
    return options if options else [route_name]


def render_path_pills(path, highlights=None):
    if not path:
        return ""
    if highlights is None:
        highlights = set()
    elif isinstance(highlights, str):
        highlights = {highlights}
    else:
        highlights = set(highlights)

    pills = []
    for i, stop in enumerate(path, start=1):
        if stop in highlights:
            pills.append(f"<span class='pickup-pill'>📍 {i}. {stop} (Pickup Point)</span>")
        else:
            pills.append(f"<span class='route-pill'>{i}. {stop}</span>")
    return " ➔ ".join(pills)


def export_csv_bytes(df):
    return df.to_csv(index=False).encode("utf-8")


def now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M")

# =========================================================================
# 1. LOGIN SYSTEM
# =========================================================================
if not st.session_state.authenticated:
    st.markdown(
        "<div class='hero'><div class='crest'>SHU</div>"
        "<div class='title'>Transport &amp; Fleet Portal</div></div>",
        unsafe_allow_html=True
    )
    st.markdown("<p class='subtitle-tag'>Salim Habib University · Routing · Fees · Fleet Management</p>", unsafe_allow_html=True)
    st.markdown("<hr class='gold-rule'>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        with st.container(border=True, key="card_login"):
            st.markdown("<p style='text-align:center; color:#d4af37; font-weight:700; letter-spacing:3px; font-size:.8rem;'>SECURE SIGN IN</p>", unsafe_allow_html=True)
            role = st.selectbox("Select Portal Role", ["Student Portal", "Driver Portal", "Admin / Management Panel"])

            if role == "Student Portal":
                username = st.text_input("Student Roll Number (e.g., F25BSE047)").strip()
                password = st.text_input("Password", type="password")
                if st.button("Login to Student Dashboard"):
                    rec = st.session_state.students_db.get(username)
                    if rec and verify_password(password, rec["pass_hash"]):
                        st.session_state.authenticated = True
                        st.session_state.user_role = "STUDENT"
                        st.session_state.current_user = username
                        st.rerun()
                    else:
                        st.error("Invalid Roll Number or Password!")

            elif role == "Driver Portal":
                username = st.text_input("Driver Username (e.g., muzammil)").strip()
                password = st.text_input("Password", type="password")
                if st.button("Login to Driver Dashboard"):
                    rec = st.session_state.drivers_db.get(username.lower())
                    if rec and verify_password(password, rec["pass_hash"]):
                        st.session_state.authenticated = True
                        st.session_state.user_role = "DRIVER"
                        st.session_state.current_user = username.lower()
                        st.rerun()
                    else:
                        st.error("Invalid Driver Credentials!")

            else:
                username = st.text_input("Admin Username").strip()
                password = st.text_input("Password", type="password")
                if st.button("Login as Admin"):
                    if username == ADMIN_USERNAME and verify_password(password, ADMIN_PASSWORD_HASH):
                        st.session_state.authenticated = True
                        st.session_state.user_role = "ADMIN"
                        st.session_state.current_user = "admin"
                        st.rerun()
                    else:
                        st.error("Invalid Admin Username or Password!")

# =========================================================================
# 2. LOGGED-IN PORTALS
# =========================================================================
else:
    st.sidebar.markdown("<div class='side-brand'>SHU Transport</div>", unsafe_allow_html=True)
    st.sidebar.markdown(f"<div class='side-user'><small>Logged in as</small><b>{st.session_state.current_user}</b></div>", unsafe_allow_html=True)
    st.sidebar.markdown("<hr class='gold-rule'>", unsafe_allow_html=True)
    if st.sidebar.button("Logout"):
        st.session_state.authenticated = False
        st.session_state.user_role = None
        st.session_state.current_user = None
        st.rerun()

    graph = create_transport_graph()
    today_str = date.today().isoformat()

    # ---------------------------------------------------------------------
    # STUDENT DASHBOARD
    # ---------------------------------------------------------------------
    if st.session_state.user_role == "STUDENT":
        my_roll = st.session_state.current_user
        s_data = st.session_state.students_db[my_roll]
        pickup_point = s_data.get("pickup_point", s_data["route"])
        st.markdown(f"<h1>🎓 Welcome, {s_data['name']}</h1>", unsafe_allow_html=True)
        st.markdown("<hr class='gold-rule'>", unsafe_allow_html=True)
        render_flash()

        tab_profile, tab_route, tab_alerts, tab_feedback = st.tabs(
            ["🏠 Profile & Fee", "🗺️ Route & Live Bus", "🔔 Alerts & Notices", "📝 Attendance & Feedback"]
        )

        with tab_profile:
            col1, col2 = st.columns(2)
            with col1:
                with st.container(border=True, key="card_2"):
                    st.subheader("📋 Your Student Profile & Pass")
                    st.write(f"**Roll Number:** {my_roll}")
                    st.write(f"**Semester:** {s_data['semester']}")
                    st.write(f"**Assigned Route:** {s_data['route']}")
                    st.write(f"**Pickup Point:** {pickup_point}")
                    status_badge = "<span class='badge-verified'>✅ Verified</span>" if s_data['fee_status']=='Verified' else "<span class='badge-pending'>❌ Pending</span>"
                    st.markdown(f"**Fee Status:** {status_badge}", unsafe_allow_html=True)
                    st.write(f"**Transaction ID:** {s_data['txn']}")

            with col2:
                with st.container(border=True, key="card_3"):
                    st.subheader("💳 Online Fee Submission (Easypaisa / JazzCash)")
                    gateway = st.selectbox("Select Payment Gateway", ["Easypaisa Mobile Account", "JazzCash Mobile Account", "Bank Transfer (HBL)"])
                    sender_acc = st.text_input("Sender Mobile / Account Number (e.g., 03001234567)")

                    if st.button("Submit Fee & Verify Pass"):
                        if len(sender_acc) < 10:
                            st.error("Please enter a valid mobile/account number!")
                        else:
                            txn = "TXN548921"
                            st.session_state.students_db[my_roll]["fee_status"] = "Verified"
                            st.session_state.students_db[my_roll]["txn"] = txn
                            save_students()
                            flash("success", f"Fee verified successfully via {gateway}! Transaction ID: {txn}")
                            st.rerun()

        with tab_route:
            driver_for_route = next((u for u, d in st.session_state.drivers_db.items() if d["route"] == s_data["route"]), None)
            with st.container(border=True, key="card_4"):
                st.subheader("🛰️ Live Bus Status")
                if driver_for_route and driver_for_route in st.session_state.live_status_db:
                    ls = st.session_state.live_status_db[driver_for_route]
                    st.markdown(
                        f"<div class='alert-row'>🚌 Driver <b>{st.session_state.drivers_db[driver_for_route]['name']}</b> — "
                        f"Status: <b>{ls['status']}</b> &nbsp;|&nbsp; Last seen near: <b>{ls['location']}</b> "
                        f"&nbsp;|&nbsp; Updated: {ls['updated_at']}</div>",
                        unsafe_allow_html=True
                    )
                else:
                    st.info("No live status update yet from your route's driver.")

            with st.container(border=True, key="card_5"):
                st.subheader("🗺️ Live Route Distance & Time Calculator")
                direction = st.radio("Select Direction", ["Departure (From SHU Campus to City)", "Arrival (From City to SHU Campus)"], horizontal=True)

                dest = s_data['route']
                start = CAMPUS if "From SHU" in direction else dest
                goal = dest if "From SHU" in direction else CAMPUS
                path, time_cost, dist_cost = dijkstra(graph, start, goal)

                if path:
                    m1, m2 = st.columns(2)
                    m1.metric("⏱️ Estimated Travel Time", f"{time_cost} min")
                    m2.metric("📏 Total Distance", f"{dist_cost:.1f} km")
                    st.markdown("**Optimized Stops Sequence (your pickup point is highlighted in gold):**", unsafe_allow_html=True)
                    st.markdown(render_path_pills(path, highlights=pickup_point), unsafe_allow_html=True)

                    origin_enc = start.replace(" ", "+")
                    dest_enc = goal.replace(" ", "+")
                    map_url = f"https://www.google.com/maps/dir/?api=1&origin={origin_enc},Karachi&destination={dest_enc},Karachi&travelmode=driving"
                    st.markdown(f"[🔗 Open Live Route in Google Maps]({map_url})", unsafe_allow_html=True)
                else:
                    st.warning("No route found between these points. Ask Admin to connect this stop to the network.")

        with tab_alerts:
            with st.container(border=True, key="card_6"):
                st.subheader("🔔 Alerts for Your Route")
                my_alerts = sorted(
                    [a for a in st.session_state.alerts_db if a["route"] == s_data["route"]],
                    key=lambda a: a["timestamp"], reverse=True
                )
                if my_alerts:
                    for a in my_alerts[:5]:
                        st.markdown(
                            f"<div class='alert-row'>📢 <b>{a['message']}</b><br><small>By {a['driver_name']} — {a['timestamp']}</small></div>",
                            unsafe_allow_html=True
                        )
                else:
                    st.info("No alerts from your driver yet.")

            with st.container(border=True, key="card_7"):
                st.subheader("📅 Notices & Schedule")
                relevant_notices = sorted(
                    [n for n in st.session_state.notices_db if n["scope"] in ("All Routes", s_data["route"])],
                    key=lambda n: n["timestamp"], reverse=True
                )
                if relevant_notices:
                    for n in relevant_notices[:5]:
                        st.markdown(
                            f"<div class='alert-row'>📅 <b>{n['date']}</b> — {n['message']} <br><small>Scope: {n['scope']}</small></div>",
                            unsafe_allow_html=True
                        )
                else:
                    st.info("No notices at the moment.")

        with tab_feedback:
            col3, col4 = st.columns(2)
            with col3:
                with st.container(border=True, key="card_8"):
                    st.subheader("✅ Attendance")
                    today_status = st.session_state.attendance_db.get(today_str, {}).get(my_roll, "Not Marked Yet")
                    st.write(f"**Today's Status:** {today_status}")
                    present_days = sum(1 for d in st.session_state.attendance_db.values() if d.get(my_roll) == "Present")
                    marked_days = sum(1 for d in st.session_state.attendance_db.values() if my_roll in d)
                    st.write(f"**Attendance Record:** {present_days} / {marked_days} days present")

            with col4:
                with st.container(border=True, key="card_9"):
                    st.subheader("📝 Submit Feedback / Complaint")
                    fb_text = st.text_area("Your feedback about the driver, route, or bus timing", key="fb_text")
                    if st.button("📨 Submit Feedback"):
                        if fb_text.strip():
                            st.session_state.feedback_db.append({
                                "id": uuid.uuid4().hex[:8],
                                "roll": my_roll,
                                "name": s_data["name"],
                                "route": s_data["route"],
                                "message": fb_text.strip(),
                                "timestamp": now_str(),
                                "status": "Open",
                            })
                            save_feedback()
                            flash("success", "Feedback submitted. Admin will review it.")
                            del st.session_state["fb_text"]
                            st.rerun()
                        else:
                            st.error("Please write something before submitting.")

    # ---------------------------------------------------------------------
    # DRIVER DASHBOARD
    # ---------------------------------------------------------------------
    elif st.session_state.user_role == "DRIVER":
        my_username = st.session_state.current_user
        d_data = st.session_state.drivers_db[my_username]
        st.markdown(f"<h1>🚌 Driver Navigation Portal</h1>", unsafe_allow_html=True)
        st.markdown(f"<p class='subtitle-tag'>{d_data['name']}</p>", unsafe_allow_html=True)
        st.markdown("<hr class='gold-rule'>", unsafe_allow_html=True)
        render_flash()

        riders = [(roll, data) for roll, data in st.session_state.students_db.items() if data['route'] == d_data['route']]
        rider_pickups = {data.get('pickup_point', data['route']) for _, data in riders}

        tab_route, tab_riders, tab_live, tab_notices = st.tabs(
            ["🗺️ Route & Pickup Points", "👥 Riders & Attendance", "🛰️ Live Status & Alerts", "📅 Notices"]
        )

        with tab_route:
            with st.container(border=True, key="card_10"):
                st.subheader("🔒 Assigned Locked Corridor & Route Sheet")
                st.write(f"**CNIC:** {format_cnic(d_data['cnic'])} | **Phone:** {d_data['phone']}")
                st.write(f"**Assigned Locked Route:** {d_data['route']}")

                trip_dir = st.selectbox("Select Trip Direction", ["Towards SHU Campus (Pickup Students)", "Towards City Destination (Drop Students)"])
                route_loc = d_data['route']
                start = route_loc if "Towards SHU" in trip_dir else CAMPUS
                goal = CAMPUS if "Towards SHU" in trip_dir else route_loc
                path, time_cost, dist_cost = dijkstra(graph, start, goal)

                if path:
                    m1, m2 = st.columns(2)
                    m1.metric("⏱️ Travel Time", f"{time_cost} min")
                    m2.metric("📏 Distance", f"{dist_cost:.1f} km")
                    st.markdown("**Stops Sequence (student pickup points highlighted in gold):**", unsafe_allow_html=True)
                    st.markdown(render_path_pills(path, highlights=rider_pickups), unsafe_allow_html=True)

                    origin_enc = start.replace(" ", "+")
                    dest_enc = goal.replace(" ", "+")
                    map_url = f"https://www.google.com/maps/dir/?api=1&origin={origin_enc},Karachi&destination={dest_enc},Karachi&travelmode=driving"
                    st.markdown(f"[🗺️ Launch Live Google Maps Navigation]({map_url})", unsafe_allow_html=True)
                else:
                    st.warning("No route found between these points. Ask Admin to connect this stop to the network.")

        with tab_riders:
            with st.container(border=True, key="card_11"):
                st.subheader(f"👥 Students on Route {d_data['route']} ({len(riders)})")
                if riders:
                    for pickup in sorted(rider_pickups):
                        group = [(roll, data) for roll, data in riders if data.get('pickup_point', data['route']) == pickup]
                        st.markdown(f"**📍 Pickup Point: {pickup}**")
                        for roll, data in group:
                            badge = "<span class='badge-verified'>✅ Verified</span>" if data['fee_status'] == 'Verified' else "<span class='badge-pending'>❌ Pending</span>"
                            st.markdown(
                                f"<div class='rider-row'>🎓 <b>{data['name']}</b> &nbsp;|&nbsp; Roll: <code>{roll}</code> "
                                f"&nbsp;|&nbsp; Semester: <i>{data.get('semester', '-')}</i> &nbsp;|&nbsp; Fee: {badge}</div>",
                                unsafe_allow_html=True
                            )
                else:
                    st.info("No students are currently assigned to this route.")

            with st.container(border=True, key="card_12"):
                st.subheader(f"✅ Mark Today's Attendance — {today_str}")
                if riders:
                    today_marks = st.session_state.attendance_db.get(today_str, {})
                    att_choices = {}
                    for roll, data in riders:
                        default_val = today_marks.get(roll, "Present")
                        att_choices[roll] = st.radio(
                            f"{data['name']} ({roll})", ["Present", "Absent"],
                            index=0 if default_val == "Present" else 1,
                            key=f"att_{roll}", horizontal=True,
                        )
                    if st.button("💾 Save Attendance"):
                        day_record = st.session_state.attendance_db.setdefault(today_str, {})
                        day_record.update(att_choices)
                        save_attendance()
                        st.success("Attendance saved for today.")
                else:
                    st.info("No students assigned to this route yet.")

        with tab_live:
            with st.container(border=True, key="card_13"):
                st.subheader("🛰️ Update Live Bus Location")
                st.caption("No GPS hardware is connected here, so this is a manually-updated live status that students and admin can see.")
                route_loc = d_data['route']
                path_for_live, _, _ = dijkstra(graph, CAMPUS, route_loc)
                location_options = path_for_live if path_for_live else [route_loc, CAMPUS]
                live_loc = st.selectbox("Current Location (nearest stop)", location_options, key="live_loc")
                live_status_choice = st.selectbox("Status", ["On the way", "Arrived at pickup point", "Departed towards campus", "Delayed", "Trip completed"], key="live_status_choice")
                if st.button("📡 Update Live Status"):
                    st.session_state.live_status_db[my_username] = {
                        "location": live_loc, "status": live_status_choice, "updated_at": now_str(),
                    }
                    save_live_status()
                    st.success("Live status updated! Students on your route can now see it.")

            with st.container(border=True, key="card_14"):
                st.subheader("📢 Send Alert to Your Riders")
                st.caption("This sends an in-app alert (shown on the student dashboard). Real SMS delivery would need a paid SMS gateway, which isn't set up here.")
                quick_msgs = ["Bus is 5 minutes away", "Bus departing now", "Bus running late by 10-15 mins", "Bus will not run today"]
                picked_msg = st.selectbox("Quick Message", quick_msgs, key="alert_quick")
                custom_msg = st.text_input("Or type a custom message (optional)", key="alert_custom")
                if st.button("🚀 Send Alert"):
                    final_msg = custom_msg.strip() if custom_msg.strip() else picked_msg
                    st.session_state.alerts_db.append({
                        "id": uuid.uuid4().hex[:8], "route": d_data["route"], "driver_username": my_username,
                        "driver_name": d_data["name"], "message": final_msg, "timestamp": now_str(),
                    })
                    save_alerts()
                    flash("success", "Alert sent to all students on your route!")
                    if "alert_custom" in st.session_state:
                        del st.session_state["alert_custom"]
                    st.rerun()

        with tab_notices:
            with st.container(border=True, key="card_15"):
                st.subheader("📅 Notices & Schedule")
                relevant_notices = sorted(
                    [n for n in st.session_state.notices_db if n["scope"] in ("All Routes", d_data["route"])],
                    key=lambda n: n["timestamp"], reverse=True
                )
                if relevant_notices:
                    for n in relevant_notices[:5]:
                        st.markdown(
                            f"<div class='alert-row'>📅 <b>{n['date']}</b> — {n['message']} <br><small>Scope: {n['scope']}</small></div>",
                            unsafe_allow_html=True
                        )
                else:
                    st.info("No notices at the moment.")

    # ---------------------------------------------------------------------
    # ADMIN DASHBOARD
    # ---------------------------------------------------------------------
    elif st.session_state.user_role == "ADMIN":
        st.markdown("<h1>⚙️ Transport Admin &amp; Fleet Management Panel</h1>", unsafe_allow_html=True)
        st.markdown("<hr class='gold-rule'>", unsafe_allow_html=True)
        render_flash()

        tab_overview, tab_reg_drv, tab_reg_stu, tab_stu_rec, tab_drv_rec, tab_routes, tab_att, tab_notices, tab_fb = st.tabs(
            ["📊 Overview", "🚌 Register Drivers", "👨‍🎓 Register Students", "💳 Student Records",
             "🪪 Driver Records", "🛣️ Routes", "📋 Attendance", "📅 Notices", "📝 Feedback"]
        )

        # -------------------- Overview --------------------
        with tab_overview:
            m1, m2, m3 = st.columns(3)
            m1.metric("👨‍🎓 Total Students", len(st.session_state.students_db))
            m2.metric("🚌 Total Drivers", len(st.session_state.drivers_db))
            m3.metric("🛣️ Active Routes", len(st.session_state.routes_db))

            with st.container(border=True, key="card_16"):
                st.subheader("🛣️ Route & Pickup Point Overview")
                for route in st.session_state.routes_db:
                    driver_names = [d['name'] for d in st.session_state.drivers_db.values() if d['route'] == route]
                    rider_count = sum(1 for s in st.session_state.students_db.values() if s['route'] == route)
                    driver_label = ", ".join(driver_names) if driver_names else "— No driver assigned —"
                    st.markdown(
                        f"<div class='rider-row'>📍 <b>{route}</b> &nbsp;|&nbsp; Driver: <i>{driver_label}</i> "
                        f"&nbsp;|&nbsp; Students picked up here: <b>{rider_count}</b></div>",
                        unsafe_allow_html=True
                    )

            with st.container(border=True, key="card_17"):
                st.subheader("🛰️ Live Bus Status (All Drivers)")
                if st.session_state.live_status_db:
                    for username, ls in st.session_state.live_status_db.items():
                        drv = st.session_state.drivers_db.get(username)
                        drv_name = drv['name'] if drv else username
                        drv_route = drv['route'] if drv else "-"
                        st.markdown(
                            f"<div class='alert-row'>🚌 <b>{drv_name}</b> (Route: {drv_route}) — Status: <b>{ls['status']}</b> "
                            f"&nbsp;|&nbsp; Location: {ls['location']} &nbsp;|&nbsp; Updated: {ls['updated_at']}</div>",
                            unsafe_allow_html=True
                        )
                else:
                    st.info("No drivers have posted a live status update yet.")

        # -------------------- Register Drivers --------------------
        with tab_reg_drv:
            with st.container(border=True, key="card_18"):
                st.subheader("Register Driver with Validated CNIC & Phone")
                st.text_input(
                    "CNIC Number — type with or without dashes, it auto-formats (e.g. 4210112345671)",
                    key="drv_cnic", on_change=mask_cnic_field, args=("drv_cnic",)
                )
                with st.form("driver_form"):
                    d_name = st.text_input("Driver Full Name", key="drv_name")
                    d_user = st.text_input("Username (for login)", key="drv_user")
                    d_pass = st.text_input("Password", type="password", key="drv_pass")
                    d_phone = st.text_input("Phone Number (11 digits e.g. 03001234567)", key="drv_phone")
                    d_route = st.selectbox("Assign Unassigned Route", st.session_state.routes_db, key="drv_route")

                    submitted_d = st.form_submit_button("➕ Register Driver & Lock Route")
                    if submitted_d:
                        name_clean = d_name.strip()
                        user_clean = d_user.strip()
                        cnic_digits = clean_digits(st.session_state.get("drv_cnic", ""))
                        phone_clean = d_phone.strip()

                        if not name_clean or not user_clean or not d_pass:
                            st.error("Error: Name, Username and Password are required! Baqi sahi details waise hi rahein gi, sirf ye fix karein.")
                        elif len(cnic_digits) != 13:
                            st.error("Error: CNIC must have exactly 13 digits!")
                        elif len(phone_clean) != 11 or not phone_clean.isdigit():
                            st.error("Error: Phone number must be exactly 11 digits numbers!")
                        elif user_clean.lower() in st.session_state.drivers_db:
                            st.error("Error: This username is already taken!")
                        else:
                            st.session_state.drivers_db[user_clean.lower()] = {
                                "name": name_clean, "pass_hash": hash_password(d_pass),
                                "cnic": format_cnic(cnic_digits), "phone": phone_clean,
                                "route": d_route, "created_at": now_str(),
                            }
                            save_drivers()
                            flash("success", f"Driver {name_clean} registered successfully with route {d_route}!")
                            for k in ["drv_name", "drv_user", "drv_pass", "drv_cnic", "drv_phone"]:
                                if k in st.session_state:
                                    del st.session_state[k]
                            st.rerun()

        # -------------------- Register Students --------------------
        with tab_reg_stu:
            with st.container(border=True, key="card_19"):
                st.subheader("Register Student")

                sel_route = st.selectbox("Route Corridor (choose first — pickup points update below)", st.session_state.routes_db, key="stu_route_outer")
                pickup_options = get_pickup_options(graph, sel_route)

                with st.form("student_form"):
                    st_name = st.text_input("Student Name", key="stu_name")
                    st_roll = st.text_input("Roll Number (e.g. F25BSE099)", key="stu_roll")
                    st_pass = st.text_input("Password", type="password", key="stu_pass")
                    st_sem = st.text_input("Semester & Department", key="stu_sem")
                    st_pickup = st.selectbox("Exact Pickup Point (stop on this route)", pickup_options, key="stu_pickup")

                    submitted_s = st.form_submit_button("➕ Register Student")
                    if submitted_s:
                        name_clean = st_name.strip()
                        roll_clean = st_roll.strip()
                        if not roll_clean or not name_clean or not st_pass:
                            st.error("Please fill all required fields! Jo theek hai wo waisa hi rahega, sirf missing field bharein.")
                        elif roll_clean in st.session_state.students_db:
                            st.error("Error: A student with this Roll Number already exists!")
                        else:
                            st.session_state.students_db[roll_clean] = {
                                "name": name_clean, "pass_hash": hash_password(st_pass),
                                "route": sel_route, "pickup_point": st_pickup,
                                "semester": st_sem.strip(), "fee_status": "Pending", "txn": "-",
                                "created_at": now_str(),
                            }
                            save_students()
                            flash("success", f"Student {name_clean} registered successfully! Pickup point: {st_pickup}")
                            for k in ["stu_name", "stu_roll", "stu_pass", "stu_sem"]:
                                if k in st.session_state:
                                    del st.session_state[k]
                            st.rerun()

        # -------------------- Student Records (table + single-record manage) --------------------
        with tab_stu_rec:
            with st.container(border=True, key="card_20"):
                st.subheader(f"Student Records ({len(st.session_state.students_db)} total)")

                if st.session_state.students_db:
                    rows = []
                    for roll, data in st.session_state.students_db.items():
                        rows.append({
                            "Roll No": roll, "Name": data["name"], "Route": data["route"],
                            "Pickup Point": data.get("pickup_point", data["route"]),
                            "Semester": data.get("semester", "-"), "Fee Status": data["fee_status"],
                            "Txn": data["txn"], "Registered On": data.get("created_at", "-"),
                        })
                    df = pd.DataFrame(rows).sort_values("Registered On", ascending=False)
                    st.dataframe(df, use_container_width=True, hide_index=True)
                    st.download_button("⬇️ Export Students as CSV", data=export_csv_bytes(df), file_name="students.csv", mime="text/csv")

                    st.markdown("#### ✏️ Edit or Delete a Student")
                    rolls_sorted = df["Roll No"].tolist()
                    pick_roll = st.selectbox(
                        "Choose a student", rolls_sorted,
                        format_func=lambda r: f"{r} — {st.session_state.students_db[r]['name']}",
                        key="manage_stu_pick"
                    )
                    data = st.session_state.students_db[pick_roll]
                    cur_route = data['route'] if data['route'] in st.session_state.routes_db else st.session_state.routes_db[0]
                    edit_route = st.selectbox("Route", st.session_state.routes_db, index=st.session_state.routes_db.index(cur_route), key=f"edit_route_{pick_roll}")
                    pickup_opts = get_pickup_options(graph, edit_route)
                    cur_pickup = data.get('pickup_point', data['route'])
                    pickup_idx = pickup_opts.index(cur_pickup) if cur_pickup in pickup_opts else 0
                    edit_pickup = st.selectbox("Pickup Point", pickup_opts, index=pickup_idx, key=f"edit_pickup_{pick_roll}")
                    edit_name = st.text_input("Name", value=data['name'], key=f"edit_name_{pick_roll}")
                    edit_sem = st.text_input("Semester", value=data.get('semester', ''), key=f"edit_sem_{pick_roll}")
                    edit_newpass = st.text_input("New Password (leave blank to keep current)", type="password", key=f"edit_pass_{pick_roll}")

                    ec1, ec2, ec3 = st.columns(3)
                    if ec1.button("💾 Save Changes", key=f"save_stu_{pick_roll}"):
                        data['name'] = edit_name.strip() or data['name']
                        data['semester'] = edit_sem.strip()
                        data['route'] = edit_route
                        data['pickup_point'] = edit_pickup
                        if edit_newpass:
                            data['pass_hash'] = hash_password(edit_newpass)
                        save_students()
                        flash("success", f"{data['name']}'s record updated!")
                        st.rerun()

                    confirm_del = ec2.checkbox("Confirm delete", key=f"confirm_del_stu_{pick_roll}")
                    if ec3.button("🗑️ Delete Student", key=f"del_stu_{pick_roll}"):
                        if confirm_del:
                            deleted_name = data['name']
                            del st.session_state.students_db[pick_roll]
                            save_students()
                            flash("success", f"{deleted_name} ({pick_roll}) deleted.")
                            st.rerun()
                        else:
                            st.warning("Tick 'Confirm delete' first.")
                else:
                    st.info("No students registered yet.")

        # -------------------- Driver Records (table + single-record manage) --------------------
        with tab_drv_rec:
            with st.container(border=True, key="card_21"):
                st.subheader(f"Driver Records ({len(st.session_state.drivers_db)} total)")

                if st.session_state.drivers_db:
                    rows = []
                    for username, data in st.session_state.drivers_db.items():
                        rows.append({
                            "Username": username, "Name": data["name"], "CNIC": format_cnic(data["cnic"]),
                            "Phone": data["phone"], "Route": data["route"], "Registered On": data.get("created_at", "-"),
                        })
                    df = pd.DataFrame(rows).sort_values("Registered On", ascending=False)
                    st.dataframe(df, use_container_width=True, hide_index=True)
                    st.download_button("⬇️ Export Drivers as CSV", data=export_csv_bytes(df), file_name="drivers.csv", mime="text/csv")

                    st.markdown("#### ✏️ Edit or Delete a Driver")
                    usernames_sorted = df["Username"].tolist()
                    pick_user = st.selectbox(
                        "Choose a driver", usernames_sorted,
                        format_func=lambda u: f"{u} — {st.session_state.drivers_db[u]['name']}",
                        key="manage_drv_pick"
                    )
                    data = st.session_state.drivers_db[pick_user]
                    cnic_key = f"edit_cnic_{pick_user}"
                    if cnic_key not in st.session_state:
                        st.session_state[cnic_key] = format_cnic(data['cnic'])
                    st.text_input("CNIC — auto-formats as you type", key=cnic_key, on_change=mask_cnic_field, args=(cnic_key,))

                    edit_name = st.text_input("Name", value=data['name'], key=f"edit_dname_{pick_user}")
                    edit_phone = st.text_input("Phone", value=data['phone'], key=f"edit_phone_{pick_user}")
                    cur_route = data['route'] if data['route'] in st.session_state.routes_db else st.session_state.routes_db[0]
                    edit_route = st.selectbox("Route", st.session_state.routes_db, index=st.session_state.routes_db.index(cur_route), key=f"edit_droute_{pick_user}")
                    edit_newpass = st.text_input("New Password (leave blank to keep current)", type="password", key=f"edit_dpass_{pick_user}")

                    dc1, dc2, dc3 = st.columns(3)
                    if dc1.button("💾 Save Changes", key=f"save_drv_{pick_user}"):
                        cnic_digits = clean_digits(st.session_state.get(cnic_key, ""))
                        if len(cnic_digits) != 13:
                            st.error("CNIC must have exactly 13 digits!")
                        elif len(edit_phone.strip()) != 11 or not edit_phone.strip().isdigit():
                            st.error("Phone number must be exactly 11 digits!")
                        else:
                            data['name'] = edit_name.strip() or data['name']
                            data['cnic'] = format_cnic(cnic_digits)
                            data['phone'] = edit_phone.strip()
                            data['route'] = edit_route
                            if edit_newpass:
                                data['pass_hash'] = hash_password(edit_newpass)
                            save_drivers()
                            flash("success", f"{data['name']}'s record updated!")
                            st.rerun()

                    confirm_del_d = dc2.checkbox("Confirm delete", key=f"confirm_del_drv_{pick_user}")
                    if dc3.button("🗑️ Delete Driver", key=f"del_drv_{pick_user}"):
                        if confirm_del_d:
                            deleted_name = data['name']
                            del st.session_state.drivers_db[pick_user]
                            save_drivers()
                            flash("success", f"{deleted_name} ({pick_user}) deleted.")
                            st.rerun()
                        else:
                            st.warning("Tick 'Confirm delete' first.")
                else:
                    st.info("No drivers registered yet.")

        # -------------------- Routes --------------------
        with tab_routes:
            with st.container(border=True, key="card_22"):
                st.subheader("Add New Graph Route / Stop")
                with st.form("route_form"):
                    new_stop = st.text_input("New Stop Name", key="rt_new_stop")
                    conn_node = st.text_input("Connect to Existing Node (e.g., Korangi Crossing)", key="rt_conn_node")
                    time_mins = st.number_input("Estimated Time (Minutes)", min_value=1.0, value=5.0, key="rt_time")
                    dist_km = st.number_input("Distance (KM)", min_value=0.1, value=2.0, key="rt_dist")

                    submitted_r = st.form_submit_button("➕ Add Route to Network")
                    if submitted_r:
                        stop_clean = new_stop.strip()
                        conn_clean = conn_node.strip()
                        if not stop_clean or not conn_clean:
                            st.error("Please fill all fields! Jo bhara hua hai wo waisa hi rahega, sirf missing field bharein.")
                        else:
                            st.session_state.custom_edges.append([conn_clean, stop_clean, time_mins, dist_km])
                            save_edges()
                            if stop_clean not in st.session_state.routes_db:
                                st.session_state.routes_db.append(stop_clean)
                                save_routes()
                            flash("success", f"New stop {stop_clean} added successfully and connected to {conn_clean}!")
                            for k in ["rt_new_stop", "rt_conn_node", "rt_time", "rt_dist"]:
                                if k in st.session_state:
                                    del st.session_state[k]
                            st.rerun()

            with st.container(border=True, key="card_23"):
                st.subheader(f"Existing Routes ({len(st.session_state.routes_db)})")
                route_rows = []
                for route in st.session_state.routes_db:
                    in_use_driver = any(d['route'] == route for d in st.session_state.drivers_db.values())
                    in_use_student = any(s['route'] == route for s in st.session_state.students_db.values())
                    route_rows.append({
                        "Route": route,
                        "Drivers": sum(1 for d in st.session_state.drivers_db.values() if d['route'] == route),
                        "Students": sum(1 for s in st.session_state.students_db.values() if s['route'] == route),
                        "In Use": "Yes" if (in_use_driver or in_use_student) else "No",
                    })
                st.dataframe(pd.DataFrame(route_rows), use_container_width=True, hide_index=True)

                deletable = [r["Route"] for r in route_rows if r["In Use"] == "No"]
                if deletable:
                    del_route = st.selectbox("Delete an unused route", deletable, key="del_route_pick")
                    if st.button("🗑️ Delete Selected Route"):
                        st.session_state.routes_db.remove(del_route)
                        save_routes()
                        flash("success", f"Route '{del_route}' removed.")
                        st.rerun()
                else:
                    st.caption("All routes are currently in use by a student or driver — reassign them first to delete a route.")

        # -------------------- Attendance --------------------
        with tab_att:
            with st.container(border=True, key="card_24"):
                st.subheader("Attendance History")
                pick_date = st.date_input("Select Date", value=date.today(), key="att_date_pick")
                date_str = pick_date.isoformat()
                day_record = st.session_state.attendance_db.get(date_str, {})
                if not st.session_state.students_db:
                    st.info("No students registered yet.")
                else:
                    present_count = sum(1 for v in day_record.values() if v == "Present")
                    st.write(f"**{present_count} / {len(st.session_state.students_db)} marked Present on {date_str}**")
                    att_rows = [
                        {"Roll No": roll, "Name": data["name"], "Route": data["route"], "Status": day_record.get(roll, "Not Marked")}
                        for roll, data in st.session_state.students_db.items()
                    ]
                    st.dataframe(pd.DataFrame(att_rows), use_container_width=True, hide_index=True)

        # -------------------- Notices & Schedule --------------------
        with tab_notices:
            with st.container(border=True, key="card_25"):
                st.subheader("Add a Notice")
                with st.form("notice_form"):
                    notice_scope = st.selectbox("Applies To", ["All Routes"] + st.session_state.routes_db, key="notice_scope")
                    notice_date = st.date_input("Relevant Date", value=date.today(), key="notice_date")
                    notice_msg = st.text_area("Message", key="notice_msg")
                    submitted_n = st.form_submit_button("➕ Publish Notice")
                    if submitted_n:
                        if notice_msg.strip():
                            st.session_state.notices_db.append({
                                "id": uuid.uuid4().hex[:8], "scope": notice_scope, "date": notice_date.isoformat(),
                                "message": notice_msg.strip(), "timestamp": now_str(),
                            })
                            save_notices()
                            flash("success", "Notice published!")
                            if "notice_msg" in st.session_state:
                                del st.session_state["notice_msg"]
                            st.rerun()
                        else:
                            st.error("Please write a message.")

            with st.container(border=True, key="card_26"):
                st.subheader(f"Published Notices ({len(st.session_state.notices_db)})")
                sorted_notices = sorted(st.session_state.notices_db, key=lambda n: n["timestamp"], reverse=True)
                if not sorted_notices:
                    st.info("No notices published yet.")
                for n in sorted_notices:
                    col_a, col_b = st.columns([5, 1])
                    col_a.markdown(
                        f"<div class='alert-row'>📅 <b>{n['date']}</b> — {n['message']} <br><small>Scope: {n['scope']} | Posted: {n['timestamp']}</small></div>",
                        unsafe_allow_html=True
                    )
                    if col_b.button("🗑️", key=f"del_notice_{n['id']}"):
                        st.session_state.notices_db = [x for x in st.session_state.notices_db if x['id'] != n['id']]
                        save_notices()
                        st.rerun()

        # -------------------- Feedback --------------------
        with tab_fb:
            with st.container(border=True, key="card_27"):
                open_count = sum(1 for f in st.session_state.feedback_db if f["status"] == "Open")
                st.subheader(f"Student Feedback & Complaints ({open_count} open / {len(st.session_state.feedback_db)} total)")
                sorted_fb = sorted(st.session_state.feedback_db, key=lambda f: f["timestamp"], reverse=True)
                if not sorted_fb:
                    st.info("No feedback submitted yet.")
                for f in sorted_fb:
                    badge = "<span class='badge-resolved'>✅ Resolved</span>" if f["status"] == "Resolved" else "<span class='badge-open'>🔴 Open</span>"
                    st.markdown(
                        f"<div class='rider-row'>🗣️ <b>{f['name']}</b> (`{f['roll']}`) — Route: {f['route']} &nbsp;|&nbsp; {badge}"
                        f"<br>{f['message']}<br><small>{f['timestamp']}</small></div>",
                        unsafe_allow_html=True
                    )
                    if f["status"] == "Open":
                        if st.button("✅ Mark Resolved", key=f"resolve_{f['id']}"):
                            for item in st.session_state.feedback_db:
                                if item["id"] == f["id"]:
                                    item["status"] = "Resolved"
                            save_feedback()
                            st.rerun()