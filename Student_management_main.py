
import base64
import html
import inspect
import json
import io
import math
import os
import random
import re
import sqlite3
from datetime import datetime, timedelta
import altair as alt
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

SIDEBAR_ICON_B64 = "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"

# ---------------------------------------------------------
# Ensure Base Config Exists Automatically
# ---------------------------------------------------------
def ensure_streamlit_config() -> None:
    os.makedirs(".streamlit", exist_ok=True)
    cfg_path = os.path.join(".streamlit", "config.toml")
    if not os.path.exists(cfg_path):
        with open(cfg_path, "w", encoding="utf-8") as f:
            f.write(
                '[theme]\n'
                'base = "light"\n'
                'backgroundColor = "#E3F3E6"\n'
                'secondaryBackgroundColor = "#8EB69B"\n'
                'textColor = "#051F20"\n'
                'primaryColor = "#235347"\n'
            )


ensure_streamlit_config()

# ---------------------------------------------------------
# Page Configuration & Compatibility Helpers
# ---------------------------------------------------------
st.set_page_config(
    page_title="STEMS — Student Evaluation & Management System",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)


def stretch_kw(fn) -> dict:
    try:
        params = inspect.signature(fn).parameters
        if "width" in params:
            return {"width": "stretch"}
        if "use_container_width" in params:
            return {"use_container_width": True}
    except Exception:
        pass
    return {}


def safe_container(key: str):
    try:
        if "key" in inspect.signature(st.container).parameters:
            return st.container(key=key)
    except Exception:
        pass
    return st.container()


def safe_columns(spec, **kwargs):
    try:
        params = inspect.signature(st.columns).parameters
        return st.columns(spec, **{k: v for k, v in kwargs.items() if k in params})
    except Exception:
        return st.columns(spec)


def notify(msg: str, icon: str = "✅") -> None:
    if hasattr(st, "toast"):
        st.toast(msg, icon=icon)
    else:
        st.success(msg)


DB_PATH = "students.db"

try:
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD") or st.secrets.get("ADMIN_PASSWORD", "STEMSMORAZHA2025")
except Exception:
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "STEMSMORAZHA2025")

# ---------------------------------------------------------
# Multi-Class SQL Configuration (7 Tables) & Semester Papers
# ---------------------------------------------------------
CLASS_CONFIG = {
    "BCA": {
        "table": "bca_students",
        "prefix": "MO25BCAR",
        "year": "2nd Year",
        "subjects": [
            ("python", "Major I — Python", 50),
            ("dmp", "Major II — D&MP", 70),
            ("statistics", "Minor I — Statistics", 70),
            ("maths", "Minor II — Maths", 70),
            ("mdc", "MDC", 50),
            ("vac", "VAC", 50),
        ],
        "track": "Software Engineering, Data Science & AI",
    },
    "B.Com Finance": {
        "table": "bcom_finance",
        "prefix": "MO25CFIR",
        "year": "2nd Year",
        "subjects": [
            ("financial_acc", "Major I — Financial Accounting", 50),
            ("corporate_law", "Major II — Corporate Law", 70),
            ("income_tax", "Minor I — Income Tax", 70),
            ("business_stats", "Minor II — Business Stats", 70),
            ("banking", "MDC — Banking & Insurance", 50),
            ("ecommerce", "VAC — E-Commerce", 50),
        ],
        "track": "Chartered Accountancy, Investment Banking & FinTech",
    },
    "B.Com Co-operation": {
        "table": "bcom_cooperation",
        "prefix": "MO25CCOR",
        "year": "2nd Year",
        "subjects": [
            ("coop_principles", "Major I — Co-op Principles", 50),
            ("financial_acc", "Major II — Financial Acc.", 70),
            ("coop_mgmt", "Minor I — Co-op Management", 70),
            ("business_law", "Minor II — Business Law", 70),
            ("rural_econ", "MDC — Rural Economics", 50),
            ("cost_acc", "VAC — Cost Accounting", 50),
        ],
        "track": "Co-operative Banking, Rural Enterprise & Auditing",
    },
    "B.Com Co-operation (B Batch)": {
        "table": "bcom_cooperation_b",
        "prefix": "MO25CCOB",
        "year": "2nd Year",
        "subjects": [
            ("coop_principles", "Major I — Co-op Principles", 50),
            ("financial_acc", "Major II — Financial Acc.", 70),
            ("coop_mgmt", "Minor I — Co-op Management", 70),
            ("business_law", "Minor II — Business Law", 70),
            ("rural_econ", "MDC — Rural Economics", 50),
            ("cost_acc", "VAC — Cost Accounting", 50),
        ],
        "track": "Co-operative Banking, Rural Enterprise & Auditing",
    },
    "B.Com Computer Application": {
        "table": "bcom_ca",
        "prefix": "MO25CCAR",
        "year": "2nd Year",
        "subjects": [
            ("financial_acc", "Major I — Financial Acc.", 50),
            ("dbms", "Major II — DBMS", 70),
            ("web_design", "Minor I — Web Design", 70),
            ("business_stats", "Minor II — Business Stats", 70),
            ("corporate_law", "MDC — Corporate Law", 50),
            ("office_auto", "VAC — Office Automation", 50),
        ],
        "track": "ERP Systems, Business Analytics & FinTech Development",
    },
    "BBA": {
        "table": "bba_students",
        "prefix": "MO25BBAR",
        "year": "2nd Year",
        "subjects": [
            ("mgmt_principles", "Major I — Management Principles", 50),
            ("business_econ", "Major II — Business Economics", 70),
            ("marketing", "Minor I — Marketing Mgmt", 70),
            ("hr_mgmt", "Minor II — HR Management", 70),
            ("financial_mgmt", "MDC — Financial Mgmt", 50),
            ("business_analytics", "VAC — Business Analytics", 50),
        ],
        "track": "Corporate Strategy, Brand Leadership & MBA Track",
    },
    "B.Sc Psychology": {
        "table": "bsc_psychology",
        "prefix": "MO25PSYR",
        "year": "2nd Year",
        "subjects": [
            ("cog_psych", "Major I — Cognitive Psychology", 50),
            ("dev_psych", "Major II — Developmental Psych.", 70),
            ("social_psych", "Minor I — Social Psychology", 70),
            ("psych_stats", "Minor II — Psych. Statistics", 70),
            ("mdc", "MDC — Stress & Wellness", 50),
            ("vac", "VAC — Counseling Skills", 50),
        ],
        "track": "Clinical Psychology, Organizational Behavior & Counseling",
    },
    "B.Sc Computer Science": {
        "table": "bsc_computer_science",
        "prefix": "MO25BSCR",
        "year": "2nd Year",
        "subjects": [
            ("dmp_bsc", "Major I — Digital & Microprocessor", 50),
            ("cpp_bsc", "Major II — C++ Programming", 70),
            ("math_bsc", "Minor I — Mathematics", 70),
            ("stat_bsc", "Minor II — Statistics", 70),
            ("mdc_bsc", "MDC — English", 50),
            ("vac_bsc", "VAC — R Programming", 50),
        ],
        "track": "Data Science, Software Development & Engineering",
    },
}

SEM1_2_PAPERS = [
    ("Major", 70), ("Minor I", 70), ("Minor II", 70),
    ("MDC", 50), ("AEC I (English)", 50), ("AEC II (Malayalam / Hindi)", 50),
]

SEM_DATES = {
    1: "11/07/2025 - 10/12/2025 (1st Year)",
    2: "01/01/2026 - 31/03/2026 (1st Year)",
    3: "01/01/2026 - 30/11/2026 (2nd Year)",
    4: "Upcoming / Custom Period (2nd Year)",
    5: "Upcoming / Custom Period (3rd Year)",
    6: "Upcoming / Custom Period (3rd Year)",
}

INITIAL_BSC_RAW = [
    ("MO25BSCR001", "Ananya V", "BSC", "2nd Year", "ananyav01@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
    ("MO25BSCR002", "Anugraha", "BSC", "2nd Year", "anugraha02@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
    ("MO25BSCR003", "Devadrika", "BSC", "2nd Year", "devadrika03@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
    ("MO25BSCR004", "Sreya", "BSC", "2nd Year", "sreya04@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
    ("MO25BSCR005", "Aromal", "BSC", "2nd Year", "aromal05@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
    ("MO25BSCR006", "Fizan", "BSC", "2nd Year", "fizan06@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
    ("MO25BSCR007", "Noushin", "BSC", "2nd Year", "noushin07@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
    ("MO25BSCR008", "Rizal", "BSC", "2nd Year", "rizal08@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
    ("MO25BSCR009", "Safwan", "BSC", "2nd Year", "safwan09@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
]

INITIAL_BCA_RAW = [
    ("MO25BCAR001", "Aishani Aneesh", "BCA", "2nd Year", "aishani01@gmail.com", 42, 38, 55, 48, 45, 40, "16/06/2007"),
    ("MO25BCAR002", "Ashritha V V", "BCA", "2nd Year", "ashritha02@gmail.com", 35, 44, 62, 51, 39, 42, "26/02/2008"),
    ("MO25BCAR003", "Basheera Noushad", "BCA", "2nd Year", "basheera03@gmail.com", 8, 1, 9, 3, 4, 6, "12/11/2007"),
    ("MO25BCAR004", "Diniya K N", "BCA", "2nd Year", "diniya04@gmail.com", 12, 35, 48, 52, 41, 38, "17/04/2008"),
    ("MO25BCAR005", "Fathimath Rafa V A", "BCA", "2nd Year", "fathimath05@gmail.com", 39, 46, 65, 58, 47, 44, "07/06/2007"),
    ("MO25BCAR006", "Jinsha K", "BCA", "2nd Year", "jinsha06@gmail.com", 45, 42, 57, 61, 44, 39, "03/12/2007"),
    ("MO25BCAR007", "Kavya K V", "BCA", "2nd Year", "kavya07@gmail.com", 32, 37, 49, 45, 40, 35, "20/08/2007"),
    ("MO25BCAR008", "Navami P", "BCA", "2nd Year", "navami08@gmail.com", 41, 43, 60, 54, 42, 47, "11/09/2007"),
    ("MO25BCAR009", "Satwika Rakesh", "BCA", "2nd Year", "satwika09@gmail.com", 38, 32, 18, 42, 39, 36, "26/11/2007"),
    ("MO25BCAR010", "Aaryav P", "BCA", "2nd Year", "aaryav10@gmail.com", 46, 48, 67, 65, 49, 43, "27/05/2006"),
    ("MO25BCAR011", "Abhishek C", "BCA", "2nd Year", "abhishek11@gmail.com", 34, 39, 52, 47, 36, 41, "04/10/2007"),
    ("MO25BCAR012", "Abhishek K P", "BCA", "2nd Year", "abhishekkp12@gmail.com", 43, 45, 63, 59, 44, 48, "15/07/2008"),
    ("MO25BCAR013", "Arav Priyesh", "BCA", "2nd Year", "arav13@gmail.com", 37, 41, 54, 50, 42, 39, "04/05/2007"),
    ("MO25BCAR014", "Karthik K", "BCA", "2nd Year", "karthik14@gmail.com", 49, 70, 70, 70, 50, 50, "17/03/2008"),
    ("MO25BCAR015", "Pranav Rajesh Nambiar", "BCA", "2nd Year", "pranav15@gmail.com", 40, 36, 51, 46, 38, 42, "23/11/2007"),
    ("MO25BCAR016", "Rohit Rajendran", "BCA", "2nd Year", "rohit16@gmail.com", 44, 43, 61, 57, 41, 46, "08/04/2007"),
    ("MO25BCAR017", "Sai Krishna K", "BCA", "2nd Year", "saikrishna17@gmail.com", 36, 40, 53, 20, 42, 37, "22/03/2007"),
    ("MO25BCAR018", "Shabaz Aman", "BCA", "2nd Year", "shabaz18@gmail.com", 50, 50, 70, 70, 50, 50, "07/11/2006"),
    ("MO25BCAR019", "Shivakrishna T", "BCA", "2nd Year", "shivakrishna19@gmail.com", 47, 44, 58, 62, 45, 41, "30/03/2008"),
    ("MO25BCAR020", "Sreehari P", "BCA", "2nd Year", "sreehari20@gmail.com", 50, 49, 69, 67, 50, 48, "19/05/2007"),
    ("MO25BCAR021", "Vignesh Nath C K", "BCA", "2nd Year", "vignesh21@gmail.com", 43, 38, 56, 53, 44, 40, "09/07/2007"),
    ("MO25BCAR022", "Vishnu K", "BCA", "2nd Year", "vishnu22@gmail.com", 35, 42, 50, 48, 41, 37, "27/03/2007"),
    ("MO25BCAR023", "Ananya E V", "BCA", "2nd Year", "ananya23@gmail.com", 39, 34, 55, 44, 38, 43, "16/06/2006"),
    ("MO25BCAR024", "Ananya V", "BCA", "2nd Year", "ananya24@gmail.com", 45, 46, 62, 59, 42, 47, "30/05/2007"),
    ("MO25BCAR025", "Diya Remeshan", "BCA", "2nd Year", "diya25@gmail.com", 37, 40, 57, 51, 39, 11, "02/10/2007"),
    ("MO25BCAR026", "Sanusha K", "BCA", "2nd Year", "sanusha26@gmail.com", 41, 44, 60, 55, 46, 42, "04/09/2007"),
    ("MO25BCAR027", "Sreeha CK", "BCA", "2nd Year", "sreeha27@gmail.com", 33, 37, 49, 43, 40, 36, "19/10/2007"),
    ("MO25BCAR028", "Sreelakshmi M V", "BCA", "2nd Year", "sreelakshmi28@gmail.com", 48, 45, 66, 63, 48, 46, "05/09/2007"),
    ("MO25BCAR029", "Abhinav M", "BCA", "2nd Year", "abhinav29@gmail.com", 50, 50, 70, 70, 50, 50, "17/06/2008"),
    ("MO25BCAR030", "Abhishek P V", "BCA", "2nd Year", "abhishek30@gmail.com", 38, 43, 52, 49, 42, 40, "26/10/2006"),
    ("MO25BCAR031", "Amegh P P", "BCA", "2nd Year", "amegh31@gmail.com", 42, 36, 54, 47, 44, 39, "29/08/2007"),
    ("MO25BCAR032", "Devadathan U", "BCA", "2nd Year", "devadathan32@gmail.com", 35, 40, 51, 45, 41, 37, "08/06/2007"),
    ("MO25BCAR033", "Gokul", "BCA", "2nd Year", "gokul33@gmail.com", 39, 42, 57, 52, 14, 43, "23/01/2008"),
    ("MO25BCAR034", "Gokul K", "BCA", "2nd Year", "gokul34@gmail.com", 46, 45, 63, 60, 44, 47, "04/02/2008"),
    ("MO25BCAR035", "Muhammed Shamil R P", "BCA", "2nd Year", "shamil35@gmail.com", 41, 38, 56, 48, 39, 42, "03/10/2007"),
    ("MO25BCAR036", "Navaneeth P", "BCA", "2nd Year", "navaneeth36@gmail.com", 14, 13, 15, 12, 18, 15, "31/12/2007"),
    ("MO25BCAR037", "Nikhil A", "BCA", "2nd Year", "nikhil37@gmail.com", 36, 39, 53, 46, 42, 38, "04/05/2007"),
    ("MO25BCAR038", "Sahal V", "BCA", "2nd Year", "sahal38@gmail.com", 47, 43, 61, 58, 46, 44, "13/05/2007"),
]

BCOM_COOP_B_NAMES = [
    "Ashna", "Diya", "Fidha", "Hana", "Hridya", "Neelima", "Niswana", "Pooja",
    "Salmath", "Swathika", "Abhinav", "Adil Ismail", "Adith", "Adithya Krishna",
    "Adithyan", "Ajil", "Aanand Krishna", "Amegh", "Anurudh", "Ankith",
    "Avinash", "Hridith", "Hrithik", "Mridul", "Niranjan", "Nived",
    "Rohith", "Sarang", "Shinith", "Sourav", "Vaishnav", "Yadunand",
]

BCOM_CA_NAMES = [
    "Amina", "Amrutha", "Devananda", "Gopika", "Greeshma",
    "Hiba", "Naaz", "Safa", "Sangeertha", "Sutharya",
    "Amjid", "Anugrah", "Ayman", "Govind", "Naveen", "Nymish",
    "Rihan", "Sabari", "Shamil", "Shezin", "Sravanan",
    "Vyshnav NK", "Vyshnav VV",
]

BBA_NAMES = [
    "Abhina Rajesh", "Ambara CV", "Ananya S", "Avanthika N", "Devanjana TN",
    "Fathimathu Safa K", "Fathimathul Rafa K", "Krishna K", "Muktha Mukesh",
    "Saniya T", "Sanjana C", "Sanjana P", "Sharon", "Sooryanandana D",
    "Suniti E S", "Vishnupriya A E",
    "Abdul Rahaman", "Abhaydev K", "Abhinav M", "Abi Raneesh", "Abilash PV",
    "Adish KV", "Adith S", "Alan TJ", "Alby", "Amardiab K", "Arjun PV",
    "Athul Krishna M", "Dhanush", "Dhanush C", "Harsh", "Karthik S",
    "Krishnajith K", "Minhaj AV", "Muhammad Safwan T", "Muhammad Zidan",
    "Muhammed Shaz", "Pranav K", "Prayag Pradeep", "Raheem N", "Razeel L",
    "Rishabkrishna MK", "Rizin CK", "Shamnas", "Sreehari", "Sreenand C",
    "Vaibhav", "Vishal", "Yadhunandhan P", "Yeshas", "Zahan",
]

BSC_PSYCH_NAMES = [
    "Fida", "Anusmaya", "Fathima", "Anjana", "Riya", "Riya",
    "Maalavika", "Ananya", "Krishnapriya", "Devanandha", "Devanjana",
]

KERALA_FIRST_NAMES = [
    "Adithya", "Nivedita", "Arjun", "Devika", "Sreerag", "Krishnapriya", "Muhammed",
    "Fathima", "Amal", "Meenakshi", "Harishankar", "Aiswarya", "Gautham", "Aleena",
    "Roshan", "Sneha", "Abhiram", "Anjali", "Vaishnav", "Sandra", "Nihal", "Fidha",
    "Akhil", "Gayathri", "Midhun", "Parvathy", "Vyshnav", "Athira", "Jithin", "Nandana",
    "Nikhil", "Malavika", "Rishikesh", "Sreelakshmi", "Kiran", "Keerthana", "Salman",
    "Raniya", "Aswin", "Gopika", "Vishal", "Archana", "Sooraj", "Lakshmi", "Suhail",
    "Shifana", "Yadhu", "Haritha", "Pranav", "Varsha", "Sidharth", "Revathi", "Bilal",
    "Diya", "Sreeram", "Neeraja", "Albin", "Merin", "Ashwin", "Arya",
]

KERALA_SURNAMES = [
    "Menon", "Nair", "Krishnan", "K P", "V V", "P P", "C K", "Nambiar", "Varma",
    "Panicker", "Kurian", "Thomas", "Joseph", "Babu", "Raj", "Prakash", "Ramesh",
    "Suresh", "Mohan", "M V", "K V", "T P", "E V", "A K", "Shaji", "Haridas",
]


def random_dob_str(rng: random.Random) -> str:
    start = datetime(2006, 1, 1)
    delta_days = (datetime(2008, 12, 31) - start).days
    return (start + timedelta(days=rng.randint(0, delta_days))).strftime("%d/%m/%Y")


def normalize_dob(raw_dob: str) -> str:
    s = re.sub(r"\s+", "", raw_dob).replace("-", "/").replace(".", "/")
    if re.match(r"^\d{8}$", s):
        return f"{s[0:2]}/{s[2:4]}/{s[4:8]}"
    m = re.match(r"^(\d{1,2})/(\d{1,2})/(\d{4})$", s)
    return f"{int(m.group(1)):02d}/{int(m.group(2)):02d}/{int(m.group(3)):04d}" if m else s


def is_valid_dob(raw_dob: str) -> bool:
    try:
        datetime.strptime(normalize_dob(raw_dob), "%d/%m/%Y")
        return True
    except ValueError:
        return False


def generate_kerala_students(class_name: str, seed_offset: int, start_adm: int, count: int = 40) -> list[tuple]:
    cfg = CLASS_CONFIG[class_name]
    rng = random.Random(2025 + seed_offset)
    used_names = set()
    rows = []
    for i in range(1, count + 1):
        adm_no, reg_no = start_adm + i - 1, f"{cfg['prefix']}{i:03d}"
        while True:
            fn, ln = rng.choice(KERALA_FIRST_NAMES).capitalize(), rng.choice(KERALA_SURNAMES)
            full_name = f"{fn} {ln}"
            if full_name not in used_names:
                used_names.add(full_name)
                break
        dob = random_dob_str(rng)
        email = f"{re.sub(r'[^a-z]', '', fn.lower())}.{cfg['prefix'][-4:].lower()}{i:02d}@gmail.com"
        marks = []
        is_topper, is_low = i in (7, 19, 32), i in (5, 14, 28)
        for idx, (_, _, max_m) in enumerate(cfg["subjects"]):
            if is_topper:
                m = rng.randint(max_m - 5, max_m)
            elif is_low and idx == (i % 6):
                m = rng.randint(12, 21)
            else:
                m = rng.randint(28 if max_m == 50 else 36, max_m - 2)
            marks.append(m)
        rows.append((adm_no, reg_no, full_name, dob, class_name, cfg["year"], email, *marks))
    return rows


def generate_named_students(class_name: str, names: list[str], seed_offset: int, start_adm: int) -> list[tuple]:
    cfg = CLASS_CONFIG[class_name]
    rng = random.Random(2025 + seed_offset)
    rows = []
    for i, full_name in enumerate(names, start=1):
        adm_no, reg_no = start_adm + i - 1, f"{cfg['prefix']}{i:03d}"
        dob = random_dob_str(rng)
        slug = re.sub(r"[^a-z]", "", full_name.lower())
        email = f"{slug}.{cfg['prefix'][-4:].lower()}{i:02d}@gmail.com"
        marks = []
        is_topper, is_low = i in (7, 19, 29, 43), i in (5, 14, 24, 39)
        for idx, (_, _, max_m) in enumerate(cfg["subjects"]):
            if is_topper:
                m = rng.randint(max_m - 5, max_m)
            elif is_low and idx == (i % 6):
                m = rng.randint(12, 21)
            else:
                m = rng.randint(28 if max_m == 50 else 36, max_m - 2)
            marks.append(m)
        rows.append((adm_no, reg_no, full_name, dob, class_name, cfg["year"], email, *marks))
    return rows


# ---------------------------------------------------------
# Custom Artwork: Halftone Dot SVG, Origami Paper Plane, College Outline
# ---------------------------------------------------------
def build_halftone_svg() -> str:
    dots = []
    for ring in range(1, 9):
        count = ring * 7
        rad = ring * 16
        for j in range(count):
            ang = (2 * math.pi * j / count) + ring * 0.22
            cx = 160 + rad * math.cos(ang)
            cy = 100 + rad * math.sin(ang)
            wave = 0.5 + 0.5 * math.sin(ang * 2 - ring * 0.42)
            r = round(0.85 + wave * 2.9, 2)
            dots.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}"/>')
    return f'<svg viewBox="0 0 320 200" xmlns="http://www.w3.org/2000/svg" class="halftone-bg-svg" preserveAspectRatio="xMidYMid slice"><g fill="currentColor">{"".join(dots)}</g></svg>'


HALFTONE_BG_SVG = build_halftone_svg()

PAPER_PLANE_SVG = (
    '<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" class="paper-plane-svg">'
    '<defs><filter id="ppShadow" x="-20%" y="-20%" width="140%" height="140%">'
    '<feDropShadow dx="0" dy="6" stdDeviation="5" flood-color="#051F20" flood-opacity="0.35"/></filter></defs>'
    '<g filter="url(#ppShadow)">'
    '<polygon points="108,14 10,60 44,72" fill="#f7f4ec" stroke="#d8d1c3" stroke-width="1"/>'
    '<polygon points="108,14 44,72 52,106" fill="#c9c1b2"/>'
    '<polygon points="108,14 52,106 60,78" fill="#dfd9cb"/>'
    '<polygon points="108,14 60,78 96,94" fill="#f2efe6" stroke="#d8d1c3" stroke-width="1"/>'
    '</g></svg>'
)

COLLEGE_OUTLINE_SVG = (
    '<svg viewBox="0 0 1200 260" xmlns="http://www.w3.org/2000/svg" class="college-outline-svg" preserveAspectRatio="xMidYMax meet">'
    '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">'
    '<line x1="20" y1="226" x2="1180" y2="226" stroke-width="1.5"/>'
    '<line x1="80" y1="240" x2="1120" y2="240" stroke-width="0.9" stroke-dasharray="6 8" opacity="0.55"/>'
    '<g stroke-width="1.2" opacity="0.82">'
    '<path d="M58 226 L58 192 M58 205 C40 202, 32 184, 42 170 C36 154, 52 140, 68 148 C82 138, 102 152, 94 170 C106 184, 96 204, 72 206"/>'
    '<path d="M116 226 L116 198 M116 208 C102 205, 98 190, 106 180 C104 166, 120 158, 130 166 C142 162, 152 176, 144 188 C150 200, 138 210, 124 208"/>'
    '<path d="M1142 226 L1142 192 M1142 205 C1160 202, 1168 184, 1158 170 C1164 154, 1148 140, 1132 148 C1118 138, 1098 152, 1106 170 C1094 184, 1104 204, 1128 206"/>'
    '<path d="M1084 226 L1084 198 M1084 208 C1098 205, 1102 190, 1094 180 C1096 166, 1080 158, 1070 166 C1058 162, 1048 176, 1056 188 C1050 200, 1062 210, 1076 208"/>'
    '</g>'
    '<rect x="155" y="102" width="385" height="124" stroke-width="1.4"/><rect x="660" y="102" width="385" height="124" stroke-width="1.4"/>'
    '<line x1="150" y1="96" x2="540" y2="96" stroke-width="1.4"/><line x1="660" y1="96" x2="1050" y2="96" stroke-width="1.4"/>'
    '<line x1="155" y1="142" x2="540" y2="142" stroke-width="1.2"/><line x1="155" y1="184" x2="540" y2="184" stroke-width="1.2"/>'
    '<line x1="660" y1="142" x2="1045" y2="142" stroke-width="1.2"/><line x1="660" y1="184" x2="1045" y2="184" stroke-width="1.2"/>'
    '<rect x="540" y="74" width="120" height="152" stroke-width="1.6"/><polygon points="532,74 600,52 668,74" stroke-width="1.5"/>'
    '<line x1="540" y1="112" x2="660" y2="112" stroke-width="1.2"/><line x1="540" y1="146" x2="660" y2="146" stroke-width="1.2"/>'
    '<line x1="540" y1="184" x2="660" y2="184" stroke-width="1.2"/><rect x="576" y="190" width="48" height="36" stroke-width="1.3"/><line x1="600" y1="190" x2="600" y2="226" stroke-width="1.1"/>'
    '<g stroke-width="1.0" opacity="0.9">'
    '<line x1="200" y1="102" x2="200" y2="226"/><line x1="245" y1="102" x2="245" y2="226"/>'
    '<line x1="290" y1="102" x2="290" y2="226"/><line x1="335" y1="102" x2="335" y2="226"/>'
    '<line x1="380" y1="102" x2="380" y2="226"/><line x1="425" y1="102" x2="425" y2="226"/>'
    '<line x1="470" y1="102" x2="470" y2="226"/><line x1="510" y1="102" x2="510" y2="226"/>'
    '<line x1="690" y1="102" x2="690" y2="226"/><line x1="730" y1="102" x2="730" y2="226"/>'
    '<line x1="775" y1="102" x2="775" y2="226"/><line x1="820" y1="102" x2="820" y2="226"/>'
    '<line x1="865" y1="102" x2="865" y2="226"/><line x1="910" y1="102" x2="910" y2="226"/>'
    '<line x1="955" y1="102" x2="955" y2="226"/><line x1="1000" y1="102" x2="1000" y2="226"/>'
    '</g></g></svg>'
)


# ---------------------------------------------------------
# Database Layer
# ---------------------------------------------------------
def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def seed_semesters_for_student(conn: sqlite3.Connection, class_name: str, reg_no: str, sem3_marks: list[int]) -> None:
    cfg = CLASS_CONFIG[class_name]
    rng = random.Random(f"sem_{reg_no}")
    for sem_num in (1, 2):
        vals = [v for pname, max_m in SEM1_2_PAPERS for v in (pname, rng.randint(32 if max_m == 70 else 24, max_m - 1), max_m)]
        conn.execute(
            """
            INSERT INTO semester_results (
                class_name, register_no, semester, exam_period,
                p1_name, p1_mark, p1_max, p2_name, p2_mark, p2_max,
                p3_name, p3_mark, p3_max, p4_name, p4_mark, p4_max,
                p5_name, p5_mark, p5_max, p6_name, p6_mark, p6_max, payment_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Paid')
            """,
            (class_name, reg_no, sem_num, SEM_DATES[sem_num], *vals),
        )
    sem3_vals = [v for (_, label, max_m), mk in zip(cfg["subjects"], sem3_marks) for v in (label, int(mk), max_m)]
    conn.execute(
        """
        INSERT INTO semester_results (
            class_name, register_no, semester, exam_period,
            p1_name, p1_mark, p1_max, p2_name, p2_mark, p2_max,
            p3_name, p3_mark, p3_max, p4_name, p4_mark, p4_max,
            p5_name, p5_mark, p5_max, p6_name, p6_mark, p6_max, payment_status
        ) VALUES (?, ?, 3, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Paid')
        """,
        (class_name, reg_no, SEM_DATES[3], *sem3_vals),
    )


def create_table_for_class(conn: sqlite3.Connection, class_name: str, seed_rows: list[tuple]) -> None:
    cfg = CLASS_CONFIG[class_name]
    table = cfg["table"]
    subj_defs = ", ".join(f"{col} INTEGER NOT NULL" for col, _, _ in cfg["subjects"])
    conn.execute(
        f"""
        CREATE TABLE IF NOT EXISTS {table} (
            id INTEGER PRIMARY KEY AUTOINCREMENT, admission_no INTEGER UNIQUE NOT NULL,
            register_no TEXT UNIQUE NOT NULL, student_name TEXT NOT NULL, dob TEXT NOT NULL,
            course TEXT NOT NULL, year TEXT NOT NULL, email TEXT UNIQUE NOT NULL,
            {subj_defs}, payment_status TEXT NOT NULL DEFAULT 'Paid'
        )
        """
    )
    if conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] == 0:
        subj_cols = ", ".join(col for col, _, _ in cfg["subjects"])
        placeholders = ", ".join(["?"] * (7 + len(cfg["subjects"]) + 1))
        conn.executemany(
            f"INSERT INTO {table} (admission_no, register_no, student_name, dob, course, year, email, {subj_cols}, payment_status) VALUES ({placeholders})",
            [(*row, "Paid") for row in seed_rows],
        )
        for row in seed_rows:
            seed_semesters_for_student(conn, class_name, row[1], list(row[7:]))


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS college_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, caption TEXT,
                image_blob BLOB NOT NULL, mime_type TEXT NOT NULL, created_at TEXT NOT NULL, expires_at TEXT NOT NULL
            )
            """
        )
        bca_cols = [r[1] for r in conn.execute("PRAGMA table_info(bca_students)").fetchall()]
        sem_cols = [r[1] for r in conn.execute("PRAGMA table_info(semester_results)").fetchall()]
        if (bca_cols and ("admission_no" not in bca_cols or "dob" not in bca_cols or "payment_status" not in bca_cols)) or (not sem_cols):
            for cfg in CLASS_CONFIG.values():
                conn.execute(f"DROP TABLE IF EXISTS {cfg['table']}")
            conn.execute("DROP TABLE IF EXISTS semester_results")

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS semester_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT, class_name TEXT NOT NULL, register_no TEXT NOT NULL,
                semester INTEGER NOT NULL, exam_period TEXT NOT NULL,
                p1_name TEXT NOT NULL, p1_mark INTEGER NOT NULL, p1_max INTEGER NOT NULL,
                p2_name TEXT NOT NULL, p2_mark INTEGER NOT NULL, p2_max INTEGER NOT NULL,
                p3_name TEXT NOT NULL, p3_mark INTEGER NOT NULL, p3_max INTEGER NOT NULL,
                p4_name TEXT NOT NULL, p4_mark INTEGER NOT NULL, p4_max INTEGER NOT NULL,
                p5_name TEXT NOT NULL, p5_mark INTEGER NOT NULL, p5_max INTEGER NOT NULL,
                p6_name TEXT NOT NULL, p6_mark INTEGER NOT NULL, p6_max INTEGER NOT NULL,
                payment_status TEXT NOT NULL DEFAULT 'Paid', UNIQUE(class_name, register_no, semester)
            )
            """
        )

        ca_exists = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='bcom_ca'").fetchone()
        if ca_exists:
            ca_cnt = conn.execute("SELECT COUNT(*) FROM bcom_ca").fetchone()[0]
            ca_first = conn.execute("SELECT student_name FROM bcom_ca WHERE register_no = 'MO25CCAR001'").fetchone()
            if ca_cnt == 40 and ca_first and ca_first[0] != "Amina":
                conn.execute("DROP TABLE bcom_ca")
                conn.execute("DELETE FROM semester_results WHERE class_name = 'B.Com Computer Application'")

        bba_exists = conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='bba_students'").fetchone()
        if bba_exists:
            bba_cnt = conn.execute("SELECT COUNT(*) FROM bba_students").fetchone()[0]
            bba_first = conn.execute("SELECT student_name FROM bba_students WHERE register_no = 'MO25BBAR001'").fetchone()
            if bba_cnt == 40 and bba_first and bba_first[0] != "Abhina Rajesh":
                conn.execute("DROP TABLE bba_students")
                conn.execute("DELETE FROM semester_results WHERE class_name = 'BBA'")

        bca_rows = [(5000 + idx, r[0], r[1], r[11], r[2], r[3], r[4], *r[5:11]) for idx, r in enumerate(INITIAL_BCA_RAW)]
        create_table_for_class(conn, "BCA", bca_rows)
        create_table_for_class(conn, "B.Com Finance", generate_kerala_students("B.Com Finance", 10, 5038, 40))
        create_table_for_class(conn, "B.Com Co-operation", generate_kerala_students("B.Com Co-operation", 20, 5078, 40))
        create_table_for_class(conn, "B.Com Co-operation (B Batch)", generate_named_students("B.Com Co-operation (B Batch)", BCOM_COOP_B_NAMES, 50, 5198))
        create_table_for_class(conn, "B.Com Computer Application", generate_named_students("B.Com Computer Application", BCOM_CA_NAMES, 30, 5118))
        create_table_for_class(conn, "BBA", generate_named_students("BBA", BBA_NAMES, 40, 5141))
        create_table_for_class(conn, "B.Sc Psychology", generate_named_students("B.Sc Psychology", BSC_PSYCH_NAMES, 60, 5230))
        bsc_rows = [
            (5300 + idx, r[0], r[1], r[11], r[2], r[3], r[4], *r[5:11])
            for idx, r in enumerate(INITIAL_BSC_RAW, start=1)
        ]
        create_table_for_class(conn, "B.Sc Computer Science", bsc_rows)
        # Additional campus-management modules (kept in the same SQLite database).
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS attendance_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT, class_name TEXT NOT NULL, register_no TEXT NOT NULL,
                attendance_date TEXT NOT NULL, status TEXT NOT NULL, session_code TEXT
            );
            CREATE TABLE IF NOT EXISTS transport_routes (
                id INTEGER PRIMARY KEY AUTOINCREMENT, route_name TEXT NOT NULL, bus_number TEXT NOT NULL,
                driver_name TEXT NOT NULL, driver_phone TEXT, route_details TEXT, active INTEGER NOT NULL DEFAULT 1
            );
            CREATE TABLE IF NOT EXISTS library_books (
                id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, author TEXT, isbn TEXT,
                copies_total INTEGER NOT NULL DEFAULT 1, copies_available INTEGER NOT NULL DEFAULT 1
            );
            CREATE TABLE IF NOT EXISTS library_loans (
                id INTEGER PRIMARY KEY AUTOINCREMENT, register_no TEXT NOT NULL, book_id INTEGER NOT NULL,
                issue_date TEXT NOT NULL, due_date TEXT NOT NULL, returned INTEGER NOT NULL DEFAULT 0
            );
            CREATE TABLE IF NOT EXISTS inventory_assets (
                id INTEGER PRIMARY KEY AUTOINCREMENT, asset_name TEXT NOT NULL, category TEXT,
                quantity INTEGER NOT NULL DEFAULT 1, location TEXT, condition_status TEXT DEFAULT 'Good'
            );
            CREATE TABLE IF NOT EXISTS timetable_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT, class_name TEXT NOT NULL, weekday TEXT NOT NULL,
                start_time TEXT NOT NULL, end_time TEXT NOT NULL, subject TEXT NOT NULL, teacher TEXT NOT NULL,
                room TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS alumni_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT, full_name TEXT NOT NULL, register_no TEXT,
                graduation_year INTEGER, course TEXT, email TEXT, current_role TEXT, organization TEXT
            );
            CREATE TABLE IF NOT EXISTS custom_classes (
                class_name TEXT PRIMARY KEY, config_json TEXT NOT NULL
            );
        """)
        conn.commit()


def load_custom_classes() -> None:
    """Load administrator-created class definitions from SQLite."""
    with get_connection() as conn:
        rows = conn.execute("SELECT class_name, config_json FROM custom_classes").fetchall()
    for class_name, config_json in rows:
        try:
            cfg = json.loads(config_json)
            CLASS_CONFIG[class_name] = cfg
            create_table_for_class_from_config(class_name)
        except (ValueError, TypeError, sqlite3.Error):
            continue


def create_table_for_class_from_config(class_name: str) -> None:
    cfg = CLASS_CONFIG[class_name]
    with get_connection() as conn:
        subj_defs = ", ".join(f"{col} INTEGER NOT NULL DEFAULT 0" for col, _, _ in cfg["subjects"])
        conn.execute(f"""
            CREATE TABLE IF NOT EXISTS {cfg['table']} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                admission_no INTEGER UNIQUE NOT NULL,
                register_no TEXT UNIQUE NOT NULL,
                student_name TEXT NOT NULL,
                dob TEXT NOT NULL,
                course TEXT NOT NULL,
                year TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                {subj_defs},
                payment_status TEXT NOT NULL DEFAULT 'Unpaid'
            )
        """)


def save_custom_class(class_name: str, cfg: dict) -> None:
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO custom_classes (class_name, config_json) VALUES (?, ?)",
            (class_name, json.dumps(cfg)),
        )
    CLASS_CONFIG[class_name] = cfg
    create_table_for_class_from_config(class_name)


def reset_all_databases() -> None:
    with get_connection() as conn:
        for cfg in CLASS_CONFIG.values():
            conn.execute(f"DROP TABLE IF EXISTS {cfg['table']}")
        conn.execute("DROP TABLE IF EXISTS semester_results")
        conn.commit()
    init_db()
    load_custom_classes()


def get_next_admission_no() -> int:
    max_adm = 4999
    with get_connection() as conn:
        for cfg in CLASS_CONFIG.values():
            val = conn.execute(f"SELECT MAX(admission_no) FROM {cfg['table']}").fetchone()[0]
            if val and int(val) > max_adm:
                max_adm = int(val)
    return max_adm + 1


def purge_expired_events() -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM college_events WHERE expires_at <= ?", (datetime.now().isoformat(),))
        conn.commit()


def fetch_active_events() -> list[dict]:
    purge_expired_events()
    with get_connection() as conn:
        rows = conn.execute("SELECT id, title, caption, image_blob, mime_type, created_at, expires_at FROM college_events ORDER BY id DESC").fetchall()
    return [{"id": r[0], "title": r[1], "caption": r[2], "image_blob": r[3], "mime_type": r[4], "created_at": r[5], "expires_at": r[6]} for r in rows]


def save_event_photo(title: str, caption: str, image_bytes: bytes, mime_type: str, expires_at: datetime) -> None:
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO college_events (title, caption, image_blob, mime_type, created_at, expires_at) VALUES (?, ?, ?, ?, ?, ?)",
            (title.strip(), caption.strip(), image_bytes, mime_type, datetime.now().isoformat(), expires_at.isoformat()),
        )
        conn.commit()


def delete_event_photo(event_id: int) -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM college_events WHERE id = ?", (event_id,))
        conn.commit()


def fetch_class_df(class_name: str) -> pd.DataFrame:
    cfg = CLASS_CONFIG[class_name]
    subj_cols = [c for c, _, _ in cfg["subjects"]]
    max_total = sum(mx for _, _, mx in cfg["subjects"])
    with get_connection() as conn:
        df = pd.read_sql_query(f"SELECT * FROM {cfg['table']} ORDER BY admission_no ASC", conn)
    if not df.empty:
        df["total"] = df[subj_cols].sum(axis=1)
        df["percentage"] = ((df["total"] / max_total) * 100).round(2)
        df["rank"] = df["total"].rank(ascending=False, method="min").astype(int)
        df = df[[c for c in df.columns if c != "payment_status"] + ["payment_status"]]
    return df


def fetch_college_toppers() -> tuple[dict | None, list[dict], int]:
    class_toppers, overall_topper, total_students = [], None, 0
    for class_name, cfg in CLASS_CONFIG.items():
        cdf = fetch_class_df(class_name)
        total_students += len(cdf)
        if not cdf.empty:
            top = cdf.loc[cdf["total"].idxmax()]
            entry = {
                "class_name": class_name, "admission_no": int(top["admission_no"]),
                "register_no": top["register_no"], "dob": str(top["dob"]),
                "student_name": top["student_name"], "total": int(top["total"]),
                "max_total": sum(mx for _, _, mx in cfg["subjects"]), "percentage": float(top["percentage"]),
            }
            class_toppers.append(entry)
            if overall_topper is None or entry["percentage"] > overall_topper["percentage"]:
                overall_topper = entry
    return overall_topper, class_toppers, total_students


def find_student_by_reg_and_dob(reg_no: str, dob_raw: str):
    clean_reg = re.sub(r"\s+", "", reg_no).upper()
    clean_dob = normalize_dob(dob_raw)
    if not clean_reg or not clean_dob:
        return None, None, None, "Please enter both your Register No and Date of Birth (DD/MM/YYYY)."
    if not is_valid_dob(clean_dob):
        return None, None, None, "Invalid Date of Birth format. Please enter as DD/MM/YYYY (e.g., 17/03/2008)."

    for class_name in CLASS_CONFIG:
        cdf = fetch_class_df(class_name)
        if not cdf.empty:
            match = cdf[cdf["register_no"].str.upper() == clean_reg]
            if not match.empty:
                stu = match.iloc[0]
                if normalize_dob(str(stu["dob"])) == clean_dob:
                    return class_name, stu, cdf, ""
                return None, None, None, f"Incorrect Date of Birth for Register No '{clean_reg}'. Please check DD/MM/YYYY."
    return None, None, None, f"No student found with Register No '{clean_reg}'. Check spelling (e.g., MO25BCAR014)."


def fetch_student_semesters(class_name: str, reg_no: str) -> dict[int, dict]:
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT semester, exam_period,
                   p1_name, p1_mark, p1_max, p2_name, p2_mark, p2_max,
                   p3_name, p3_mark, p3_max, p4_name, p4_mark, p4_max,
                   p5_name, p5_mark, p5_max, p6_name, p6_mark, p6_max, payment_status
            FROM semester_results WHERE class_name = ? AND UPPER(register_no) = ? ORDER BY semester ASC
            """,
            (class_name, reg_no.strip().upper()),
        ).fetchall()
    return {
        int(r[0]): {
            "semester": int(r[0]), "exam_period": r[1],
            "papers": [(r[2], int(r[3]), int(r[4])), (r[5], int(r[6]), int(r[7])), (r[8], int(r[9]), int(r[10])), (r[11], int(r[12]), int(r[13])), (r[14], int(r[15]), int(r[16])), (r[17], int(r[18]), int(r[19]))],
            "payment_status": r[20],
        }
        for r in rows
    }


def fetch_class_semester_stats(class_name: str, semester: int) -> tuple[list[float], list[float]]:
    with get_connection() as conn:
        avg_row = conn.execute("SELECT AVG(p1_mark), AVG(p2_mark), AVG(p3_mark), AVG(p4_mark), AVG(p5_mark), AVG(p6_mark) FROM semester_results WHERE class_name = ? AND semester = ?", (class_name, semester)).fetchone()
        max_row = conn.execute("SELECT MAX(p1_mark), MAX(p2_mark), MAX(p3_mark), MAX(p4_mark), MAX(p5_mark), MAX(p6_mark) FROM semester_results WHERE class_name = ? AND semester = ?", (class_name, semester)).fetchone()
    avgs = [float(x or 0.0) for x in avg_row] if avg_row and avg_row[0] is not None else [0.0] * 6
    maxs = [float(x or 0.0) for x in max_row] if max_row and max_row[0] is not None else [0.0] * 6
    return avgs, maxs


def upsert_semester_record(class_name: str, reg_no: str, semester: int, exam_period: str, papers: list[tuple[str, int, int]], payment_status: str) -> None:
    flat_papers = [v for pn, pm, px in papers for v in (pn.strip(), int(pm), int(px))]
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO semester_results (
                class_name, register_no, semester, exam_period,
                p1_name, p1_mark, p1_max, p2_name, p2_mark, p2_max, p3_name, p3_mark, p3_max,
                p4_name, p4_mark, p4_max, p5_name, p5_mark, p5_max, p6_name, p6_mark, p6_max, payment_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(class_name, register_no, semester) DO UPDATE SET
                exam_period = excluded.exam_period, p1_name = excluded.p1_name, p1_mark = excluded.p1_mark, p1_max = excluded.p1_max,
                p2_name = excluded.p2_name, p2_mark = excluded.p2_mark, p2_max = excluded.p2_max, p3_name = excluded.p3_name, p3_mark = excluded.p3_mark, p3_max = excluded.p3_max,
                p4_name = excluded.p4_name, p4_mark = excluded.p4_mark, p4_max = excluded.p4_max, p5_name = excluded.p5_name, p5_mark = excluded.p5_mark, p5_max = excluded.p5_max,
                p6_name = excluded.p6_name, p6_mark = excluded.p6_mark, p6_max = excluded.p6_max, payment_status = excluded.payment_status
            """,
            (class_name, reg_no.strip().upper(), semester, exam_period.strip(), *flat_papers, payment_status),
        )
        if semester == 3:
            cfg = CLASS_CONFIG[class_name]
            set_subjs = ", ".join(f"{c} = ?" for c, _, _ in cfg["subjects"])
            conn.execute(f"UPDATE {cfg['table']} SET {set_subjs}, payment_status = ? WHERE UPPER(register_no) = ?", (*[int(p[1]) for p in papers], payment_status, reg_no.strip().upper()))
        conn.commit()


def update_student_profile_only(class_name: str, student_id: int, name: str, year: str, email: str) -> tuple[bool, str]:
    table = CLASS_CONFIG[class_name]["table"]
    try:
        with get_connection() as conn:
            conn.execute(f"UPDATE {table} SET student_name = ?, year = ?, email = ? WHERE id = ?", (name.strip(), year.strip(), email.strip().lower(), student_id))
            conn.commit()
        return True, "Your profile details have been updated."
    except sqlite3.IntegrityError as e:
        return (False, f"Email '{email}' is already used by another student.") if "email" in str(e).lower() else (False, f"Database error: {e}")


def add_student_to_class(class_name: str, adm_no: int, reg_no: str, name: str, dob: str, year: str, email: str, marks: list[int], payment_status: str):
    cfg = CLASS_CONFIG[class_name]
    subj_cols = ", ".join(c for c, _, _ in cfg["subjects"])
    placeholders = ", ".join(["?"] * (7 + len(marks) + 1))
    norm_reg, norm_dob = reg_no.strip().upper(), normalize_dob(dob)
    try:
        with get_connection() as conn:
            conn.execute(
                f"INSERT INTO {cfg['table']} (admission_no, register_no, student_name, dob, course, year, email, {subj_cols}, payment_status) VALUES ({placeholders})",
                (adm_no, norm_reg, name.strip(), norm_dob, class_name, year.strip(), email.strip().lower(), *marks, payment_status),
            )
            seed_semesters_for_student(conn, class_name, norm_reg, marks)
            conn.execute("UPDATE semester_results SET payment_status = ? WHERE class_name = ? AND register_no = ? AND semester = 3", (payment_status, class_name, norm_reg))
            conn.commit()
        return True, f"Added {name.strip()} (Adm #{adm_no}, {norm_reg}) to {class_name}."
    except sqlite3.IntegrityError as e:
        msg = str(e).lower()
        if "admission_no" in msg:
            return False, f"Admission No '{adm_no}' already exists in {class_name}."
        if "register_no" in msg:
            return False, f"Register No '{reg_no}' already exists in {class_name}."
        if "email" in msg:
            return False, f"Email '{email}' is already registered in {class_name}."
        return False, f"Database error: {e}"


def update_student_in_class(class_name: str, student_id: int, old_reg_no: str, adm_no: int, reg_no: str, name: str, dob: str, year: str, email: str, marks: list[int], payment_status: str):
    cfg = CLASS_CONFIG[class_name]
    set_subjs = ", ".join(f"{c} = ?" for c, _, _ in cfg["subjects"])
    norm_reg, norm_dob = reg_no.strip().upper(), normalize_dob(dob)
    try:
        with get_connection() as conn:
            conn.execute(
                f"UPDATE {cfg['table']} SET admission_no = ?, register_no = ?, student_name = ?, dob = ?, year = ?, email = ?, {set_subjs}, payment_status = ? WHERE id = ?",
                (adm_no, norm_reg, name.strip(), norm_dob, year.strip(), email.strip().lower(), *marks, payment_status, student_id),
            )
            conn.execute("UPDATE semester_results SET register_no = ? WHERE class_name = ? AND UPPER(register_no) = ?", (norm_reg, class_name, old_reg_no.strip().upper()))
            sem3_sets = ", ".join(f"p{i+1}_mark = ?" for i in range(6))
            conn.execute(f"UPDATE semester_results SET {sem3_sets}, payment_status = ? WHERE class_name = ? AND register_no = ? AND semester = 3", (*marks, payment_status, class_name, norm_reg))
            conn.commit()
        return True, f"Updated all details and Sem 3 marks for {name.strip()}."
    except sqlite3.IntegrityError as e:
        msg = str(e).lower()
        if "admission_no" in msg:
            return False, f"Another student already uses Admission No '{adm_no}'."
        if "register_no" in msg:
            return False, f"Another student already uses Register No '{reg_no}'."
        if "email" in msg:
            return False, f"Another student already uses Email '{email}'."
        return False, f"Database error: {e}"


def delete_student_from_class(class_name: str, student_id: int, reg_no: str) -> None:
    table = CLASS_CONFIG[class_name]["table"]
    with get_connection() as conn:
        conn.execute(f"DELETE FROM {table} WHERE id = ?", (student_id,))
        conn.execute("DELETE FROM semester_results WHERE class_name = ? AND UPPER(register_no) = ?", (class_name, reg_no.strip().upper()))
        conn.commit()


def is_valid_email(email: str) -> bool:
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email.strip()))


def render_themed_dataframe(df_in: pd.DataFrame, rename_map: dict[str, str] | None = None, subject_keys: list[str] | None = None, max_height: int = 460) -> None:
    if df_in.empty:
        st.info("No rows to display.")
        return
    subject_keys, rename_map, cols = subject_keys or [], rename_map or {}, list(df_in.columns)
    th_html = "".join(f"<th>{html.escape(rename_map.get(c, c))}</th>" for c in cols)
    rows_html = []
    for _, row in df_in.iterrows():
        cells = []
        for c in cols:
            val = row[c]
            if c in ("payment_status", "Payment"):
                cls = "badge-paid" if str(val).strip().lower() == "paid" else "badge-unpaid"
                cell_str = f'<span class="{cls}">{html.escape(str(val))}</span>'
            elif c == "percentage":
                cell_str = f'<span class="badge-info">{float(val):.2f}%</span>'
            elif c == "rank":
                cell_str = f'<span class="badge-rank">#{int(val)}</span>'
            elif c == "Status":
                cls = "badge-unpaid" if "Alert" in str(val) else "badge-paid"
                cell_str = f'<span class="{cls}">{html.escape(str(val))}</span>'
            elif c in subject_keys and isinstance(val, (int, float)) and val < 25:
                cell_str = f'<span class="badge-unpaid">{int(val)}</span>'
            elif c == "register_no":
                cell_str = f'<code class="code-pill">{html.escape(str(val))}</code>'
            else:
                cell_str = html.escape(str(val))
            cells.append(f"<td>{cell_str}</td>")
        rows_html.append(f"<tr>{''.join(cells)}</tr>")
    st.markdown(f'<div class="themed-df-wrap" style="max-height:{max_height}px;"><table class="themed-df-table"><thead><tr>{th_html}</tr></thead><tbody>{"".join(rows_html)}</tbody></table></div>', unsafe_allow_html=True)


# ---------------------------------------------------------
# Initialize DB & Session State
# ---------------------------------------------------------
init_db()
load_custom_classes()
for k, v in [("page", "Home"), ("theme_mode", "light"), ("student_reg_no", ""), ("student_dob", ""), ("stu_reg_input", ""), ("stu_dob_input", ""), ("admin_authenticated", False)]:
    if k not in st.session_state:
        st.session_state[k] = v


# ---------------------------------------------------------
# Theme CSS
# ---------------------------------------------------------
def inject_theme_css(active_page: str, mode: str) -> None:
    active_key = {"Home": "nav_home", "Student Login": "nav_student", "Manage": "nav_manage"}.get(active_page, "nav_home")

    if mode == "light":
        app_bg = "#E3F3E6"
        app_grad = "radial-gradient(circle at 18% 8%, rgba(142,182,155,0.45) 0%, transparent 45%), radial-gradient(circle at 86% 85%, rgba(35,83,71,0.16) 0%, transparent 48%)"
        text_main, text_muted, stems_color = "#051F20", "#235347", "#163832"
        nav_bg, nav_border, nav_text = "rgba(244,250,245,0.88)", "rgba(35,83,71,0.26)", "#235347"
        nav_active_bg = "radial-gradient(circle at 50% 100%, rgba(35,83,71,0.18), transparent 72%)"
        cta_bg, cta_fg = "#235347", "#ffffff"
        sec_btn_bg, sec_btn_fg, sec_btn_border = "#cde5d3", "#0B2B26", "#8EB69B"
        glass_bg = "linear-gradient(155deg, rgba(255,255,255,0.80) 0%, rgba(218,237,223,0.78) 100%)"
        glass_border = "rgba(35,83,71,0.22)"
        card_bg = "linear-gradient(155deg, rgba(142,182,155,0.34) 0%, rgba(218,237,223,0.76) 100%)"
        card_border = "rgba(22,56,50,0.24)"
        pin_outer_bg, pin_inner_bg = "#ffffff", "#edf6ef"
        halftone_col = "#163832"
        outline_color = "rgba(11,43,38,0.28)"
        input_bg, input_border, input_text_col, placeholder_col = "#f9fcfa", "rgba(35,83,71,0.38)", "#000000", "#235347"
        uploader_bg, code_bg, code_fg = "#d7ebdc", "rgba(35,83,71,0.14)", "#0B2B26"
        df_wrap_bg, df_head_bg, df_head_fg = "rgba(255,255,255,0.92)", "#d7ebdc", "#0B2B26"
        df_row_alt, df_row_hover, df_cell_fg, df_border = "rgba(35,83,71,0.04)", "rgba(142,182,155,0.22)", "#051F20", "rgba(35,83,71,0.14)"
        bento_shell_bg, bento_card_bg = "rgba(255,255,255,0.86)", "#ffffff"
        alert_bg, alert_fg, alert_border = "rgba(255,255,255,0.92)", "#051F20", "rgba(35,83,71,0.35)"
        footer_bg = "linear-gradient(155deg, rgba(255,255,255,0.84) 0%, rgba(212,233,218,0.86) 100%)"
        accent_color, shadow_col = "#235347", "rgba(5,31,32,0.12)"
    else:
        app_bg = "#051F20"
        app_grad = "radial-gradient(circle at 50% 10%, rgba(35,83,71,0.38) 0%, transparent 48%), radial-gradient(circle at 18% 72%, rgba(142,182,155,0.12) 0%, transparent 44%)"
        text_main, text_muted, stems_color = "#E3F3E6", "#8EB69B", "#8EB69B"
        nav_bg, nav_border, nav_text = "rgba(11,43,38,0.84)", "rgba(142,182,155,0.28)", "#8EB69B"
        nav_active_bg = "radial-gradient(circle at 50% 100%, rgba(142,182,155,0.26), transparent 72%)"
        cta_bg, cta_fg = "#8EB69B", "#051F20"
        sec_btn_bg, sec_btn_fg, sec_btn_border = "#163832", "#E3F3E6", "rgba(142,182,155,0.35)"
        glass_bg = "linear-gradient(155deg, rgba(22,56,50,0.84) 0%, rgba(11,43,38,0.90) 100%)"
        glass_border = "rgba(142,182,155,0.24)"
        card_bg = "linear-gradient(175deg, rgba(35,83,71,0.58) 0%, rgba(11,43,38,0.92) 100%)"
        card_border = "rgba(142,182,155,0.30)"
        pin_outer_bg, pin_inner_bg = "#0B2B26", "#163832"
        halftone_col = "#8EB69B"
        outline_color = "rgba(142,182,155,0.24)"
        input_bg, input_border, input_text_col, placeholder_col = "#0B2B26", "rgba(142,182,155,0.34)", "#E3F3E6", "#8EB69B"
        uploader_bg, code_bg, code_fg = "#0B2B26", "rgba(142,182,155,0.16)", "#8EB69B"
        df_wrap_bg, df_head_bg, df_head_fg = "#0B2B26", "#163832", "#8EB69B"
        df_row_alt, df_row_hover, df_cell_fg, df_border = "rgba(142,182,155,0.04)", "rgba(142,182,155,0.12)", "#E3F3E6", "rgba(142,182,155,0.14)"
        bento_shell_bg, bento_card_bg = "rgba(11,43,38,0.88)", "#163832"
        alert_bg, alert_fg, alert_border = "rgba(11,43,38,0.95)", "#E3F3E6", "rgba(142,182,155,0.36)"
        footer_bg = "linear-gradient(155deg, rgba(22,56,50,0.88) 0%, rgba(11,43,38,0.94) 100%)"
        accent_color, shadow_col = "#8EB69B", "rgba(0,0,0,0.65)"

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
        html, body, [data-testid="stAppViewContainer"], .stApp {{
            background-color: {app_bg} !important; background-image: {app_grad} !important;
            color: {text_main} !important; font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        }}
        [data-testid="stAppViewContainer"] p, [data-testid="stAppViewContainer"] label,
        [data-testid="stAppViewContainer"] h1, [data-testid="stAppViewContainer"] h2,
        [data-testid="stAppViewContainer"] h3, [data-testid="stAppViewContainer"] h4,
        [data-testid="stAppViewContainer"] h5 {{ color: {text_main} !important; }}
        [data-testid="stCaptionContainer"] p {{ color: {text_muted} !important; }}
        code {{ background-color: {code_bg} !important; color: {code_fg} !important; border: 1px solid {glass_border} !important; border-radius: 6px !important; padding: 2px 6px !important; }}
        [data-testid="stHeader"] {{ background: transparent !important; height: 0 !important; }}
        [data-testid="stToolbar"], #MainMenu, footer {{ display: none !important; }}
        /* Keep the sidebar open/close control visible and anchored at the top-left. */
        [data-testid="collapsedControl"], [data-testid="stSidebarCollapsedControl"],
        [data-testid="stSidebarCollapseButton"] {{
            display: flex !important; visibility: visible !important; opacity: 1 !important;
            position: fixed !important; top: 12px !important; left: 12px !important;
            z-index: 1000000 !important; margin: 0 !important;
        }}
        [data-testid="collapsedControl"] button, [data-testid="stSidebarCollapsedControl"] button,
        [data-testid="stSidebarCollapseButton"] button {{
            width: 42px !important; height: 42px !important; min-width: 42px !important;
            border-radius: 13px !important; background: #0B2B26 !important;
            border: 1px solid rgba(142,182,155,.55) !important;
            box-shadow: 0 5px 18px rgba(5,25,21,.20) !important;
        }}
        [data-testid="collapsedControl"] svg, [data-testid="stSidebarCollapsedControl"] svg,
        [data-testid="stSidebarCollapseButton"] svg {{ color: #E3F3E6 !important; fill: #E3F3E6 !important; }}
        [data-testid="stSidebar"] {{ display: block !important; background: linear-gradient(180deg, #0B2B26 0%, #163832 100%) !important; border-right: 1px solid rgba(142,182,155,.25); }}
        [data-testid="stSidebar"] * {{ color: #E3F3E6 !important; }}
        [data-testid="stSidebar"] [data-testid="stRadio"] label {{ padding: 9px 12px; border-radius: 12px; }}
        [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {{ background: rgba(142,182,155,.16); }}
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2 {{ color: #E3F3E6 !important; }}
        [data-testid="stSidebar"] [data-testid="stRadio"] > div {{ gap: 5px !important; }}
        [data-testid="stSidebar"] [data-testid="stRadio"] label {{ min-height: 42px; align-items: center; transition: background .18s ease, transform .18s ease; }}
        [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {{ transform: translateX(2px); }}
        .block-container {{ max-width: 1220px !important; padding-top: 1.25rem !important; padding-bottom: 2rem !important; }}
        button {{ white-space: normal !important; border-radius: 12px !important; transition: transform .16s ease, box-shadow .16s ease !important; }}
        button:hover {{ transform: translateY(-1px); }}
        .st-key-home_footer_links [data-testid="stButton"] button {{
            justify-content: flex-start !important; text-align: left !important;
            background: transparent !important; border: 0 !important; box-shadow: none !important;
            color: {text_muted} !important; padding: 5px 2px !important; min-height: 30px !important;
            font-weight: 500 !important;
        }}
        .st-key-home_footer_links [data-testid="stButton"] button:hover {{
            color: {accent_color} !important; background: rgba(142,182,155,.10) !important;
            transform: translateX(3px) !important;
        }}
        [data-testid="stTextInput"] input, [data-testid="stDateInput"] input, [data-testid="stSelectbox"] > div {{ border-radius: 12px !important; }}
        [data-testid="stMetric"] {{ background: rgba(142,182,155,.10); border: 1px solid {glass_border}; border-radius: 16px; padding: 14px; }}
        @media (max-width: 760px) {{
            .block-container {{ padding-left: 1rem !important; padding-right: 1rem !important; }}
            .stems-footer-wrap {{ padding: 18px !important; }}
            .footer-grid {{ grid-template-columns: 1fr !important; }}
            .st-key-header_row {{ margin-bottom: .65rem !important; }}
            .st-key-top_navbar {{ max-width: 100% !important; padding: 4px 6px !important; }}
            .st-key-top_navbar [data-testid="stHorizontalBlock"] {{ gap: 4px !important; }}
            .st-key-nav_home button, .st-key-nav_student button, .st-key-nav_manage button {{
                font-size: .76rem !important; padding: 7px 10px !important; min-height: 38px !important;
            }}
            .st-key-nav_cta button {{ font-size: .74rem !important; padding: 7px 10px !important; min-height: 38px !important; }}
            .st-key-nav_logo button {{ width: 38px !important; min-width: 38px !important; height: 38px !important; min-height: 38px !important; }}
            .st-key-theme_btn button {{ width: 42px !important; min-width: 42px !important; height: 38px !important; min-height: 38px !important; padding: 0 6px !important; }}
        }}
        iframe[height="0"] {{ display: block !important; height: 0 !important; margin: 0 !important; padding: 0 !important; border: none !important; }}

        /* Readable Alerts in Light & Dark Mode */
        [data-testid="stAlert"] {{
            background-color: {alert_bg} !important;
            border: 1px solid {alert_border} !important;
            border-radius: 14px !important;
            color: {alert_fg} !important;
        }}
        [data-testid="stAlert"] p, [data-testid="stAlert"] span {{ color: {alert_fg} !important; font-weight: 500 !important; }}

        /* Navbar & Theme Toggle */
        .st-key-header_row {{ position: relative; z-index: 60; margin-bottom: 0.9rem; }}
        .st-key-top_navbar {{
            width: 100%; max-width: 640px; margin: 0 auto; background: {nav_bg};
            backdrop-filter: blur(22px) saturate(160%); -webkit-backdrop-filter: blur(22px) saturate(160%);
            border: 1px solid {nav_border}; border-radius: 999px; padding: 5px 8px; box-shadow: 0 8px 30px {shadow_col};
            overflow-x: auto !important; overflow-y: hidden !important; -webkit-overflow-scrolling: touch !important; scrollbar-width: none !important;
        }}
        .st-key-top_navbar::-webkit-scrollbar {{ display: none !important; }}
        .st-key-top_navbar [data-testid="stVerticalBlock"] {{ width: max-content !important; min-width: 100% !important; }}
        .st-key-top_navbar [data-testid="stHorizontalBlock"] {{
            display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important;
            align-items: center !important; justify-content: space-between !important;
            width: max-content !important; min-width: 100% !important; gap: 6px !important;
        }}
        .st-key-top_navbar [data-testid="stColumn"], .st-key-top_navbar [data-testid="column"] {{
            width: auto !important; min-width: max-content !important; max-width: none !important; flex: 0 0 auto !important;
        }}
        .st-key-top_navbar .stElementContainer, .st-key-top_navbar .stButton {{ width: auto !important; }}
        .st-key-nav_logo button {{
            width: 44px !important; min-width: 44px !important; height: 44px !important; min-height: 44px !important;
            padding: 0 !important; border-radius: 50% !important;
            background: #E7F0E5 !important;
            border: 1px solid rgba(35,83,71,.20) !important;
            box-shadow: 0 4px 14px {shadow_col} !important;
            display: flex !important; align-items: center !important; justify-content: center !important;
        }}
        .st-key-nav_logo button p, .st-key-nav_logo button span {{
            color: #235347 !important; font-size: 25px !important; line-height: 1 !important;
            font-weight: 800 !important; visibility: visible !important;
        }}
        .st-key-nav_home button, .st-key-nav_student button, .st-key-nav_manage button {{
            background: transparent !important; border: none !important; font-size: 0.85rem !important;
            font-weight: 500 !important; padding: 6px 14px !important; border-radius: 999px !important; box-shadow: none !important;
        }}
        .st-key-nav_home button, .st-key-nav_home button *, .st-key-nav_student button, .st-key-nav_student button *,
        .st-key-nav_manage button, .st-key-nav_manage button * {{ color: {nav_text} !important; }}
        .st-key-{active_key} button {{ background: {nav_active_bg} !important; }}
        .st-key-{active_key} button, .st-key-{active_key} button * {{ color: {text_main} !important; font-weight: 700 !important; }}
        .st-key-nav_cta button {{ background: {cta_bg} !important; border: none !important; border-radius: 999px !important; font-size: 0.82rem !important; font-weight: 600 !important; padding: 7px 16px !important; }}
        .st-key-nav_cta button, .st-key-nav_cta button * {{ color: {cta_fg} !important; }}
        .st-key-theme_toggle_wrap {{ display: flex; justify-content: flex-end; }}
        .st-key-theme_btn button {{
            width: 64px !important; min-width: 64px !important; height: 40px !important; min-height: 40px !important;
            padding: 0 10px !important; border-radius: 999px !important; background: {nav_bg} !important;
            backdrop-filter: blur(18px) !important; border: 1px solid {nav_border} !important; font-size: 0.78rem !important; font-weight: 700 !important; box-shadow: 0 6px 22px {shadow_col} !important;
        }}
        .st-key-theme_btn button, .st-key-theme_btn button * {{ color: {text_main} !important; }}

        /* Fixed STEMS & Symmetrical College Outline */
        .st-key-hero_behind_wrap {{
            position: fixed !important; top: 82px !important; left: 50% !important; transform: translateX(-50%) !important;
            width: 100% !important; max-width: 1160px !important; height: 0 !important; overflow: visible !important;
            z-index: 0 !important; pointer-events: none !important; margin: 0 !important; padding: 0 !important;
        }}
        .stems-hero-title {{ text-align: center; font-size: clamp(4.5rem, 14vw, 9.8rem); font-weight: 900; letter-spacing: -0.04em; line-height: 0.88; color: {stems_color}; margin: 0 !important; user-select: none; }}
        .college-outline-backdrop {{
            position: relative;
            z-index: 1;
            width: 100%;
            max-width: 1180px;
            margin: 12px auto 0 auto;
            pointer-events: none;
            color: {outline_color};
            opacity: 0.92;
        }}
        .college-outline-svg {{ width: 100%; height: auto; display: block; }}

        .st-key-event_glass_col, .st-key-liquid_welcome, .st-key-liquid_panel,
        .st-key-cards_row_wrap, .arch-divider, .stems-footer-wrap {{ position: relative; z-index: 2; }}
        .st-key-event_glass_col {{
            margin-top: 66px !important; background: {glass_bg} !important; backdrop-filter: blur(26px) saturate(165%) !important;
            border: 1px solid {glass_border} !important; border-radius: 22px !important; padding: 20px 24px !important; box-shadow: 0 20px 48px {shadow_col} !important;
        }}
        .st-key-liquid_panel {{ margin-top: 66px !important; }}
        .st-key-liquid_welcome, .st-key-liquid_panel {{
            background: {glass_bg} !important; backdrop-filter: blur(28px) saturate(165%) !important;
            border: 1px solid {glass_border} !important; border-radius: 24px !important; padding: 26px 28px !important; box-shadow: 0 24px 56px {shadow_col} !important;
        }}
        .welcome-badge {{ display: inline-block; padding: 4px 12px; border-radius: 999px; background: rgba(35,83,71,0.14); border: 1px solid {glass_border}; font-size: 0.74rem; color: {text_main}; letter-spacing: 0.04em; text-transform: uppercase; font-weight: 600; margin-bottom: 10px; }}
        .welcome-heading {{ font-size: clamp(1.65rem, 3vw, 2.3rem); font-weight: 800; letter-spacing: -0.03em; color: {text_main}; margin: 0 0 8px 0; }}
        .welcome-sub {{ font-size: 0.95rem; color: {text_muted}; max-width: 780px; line-height: 1.55; margin: 0; }}

        /* Topper Zig-Zag Pinned Stage & Flying Paper Plane */
        .topper-flight-stage {{
            position: relative; z-index: 2; width: 100%; max-width: 920px;
            margin: 0 auto; padding: 36px 12px 24px 12px;
        }}
        .flight-path-svg {{
            position: absolute; top: 90px; left: 50%; transform: translateX(-50%);
            width: 82%; height: calc(100% - 140px); pointer-events: none; z-index: 1;
            color: {accent_color}; opacity: 0.42;
        }}
        #stems-paper-plane {{
            position: absolute; top: 0; left: 50%; width: 66px; height: 66px;
            margin-left: -33px; z-index: 25; pointer-events: none; will-change: transform;
            transform: translate3d(0px, 6px, 0) rotate(135deg);
        }}
        .paper-plane-svg {{ width: 100%; height: 100%; display: block; }}

        @supports (animation-timeline: view()) {{
            @keyframes cssPlaneFallback {{
                0% {{ transform: translate3d(0px, 6px, 0) rotate(135deg); }}
                25% {{ transform: translate3d(90px, 240px, 0) rotate(155deg); }}
                50% {{ transform: translate3d(-40px, 500px, 0) rotate(495deg); }}
                75% {{ transform: translate3d(80px, 760px, 0) rotate(475deg); }}
                100% {{ transform: translate3d(180px, 1020px, 0) rotate(495deg); }}
            }}
            #stems-paper-plane {{
                animation: cssPlaneFallback linear both;
                animation-timeline: view();
                animation-range: entry 15% exit 80%;
            }}
        }}

        .pin-card-wrap {{ position: relative; z-index: 3; width: 47%; margin-bottom: 24px; }}
        .pin-card-wrap.pin-hero {{ width: 72%; margin: 0 auto 38px auto; transform: rotate(-1deg); }}
        .pin-card-wrap.pin-right {{ margin-left: 52%; transform: rotate(3deg); }}
        .pin-card-wrap.pin-left {{ margin-left: 1%; transform: rotate(-3deg); }}
        .pin-card-outer {{ position: relative; background: {pin_outer_bg}; border: 1px solid {card_border}; border-radius: 22px; padding: 10px; box-shadow: 0 18px 40px {shadow_col}; }}
        .pin-grommet {{ position: relative; z-index: 4; width: 18px; height: 18px; margin: 2px auto 8px auto; border-radius: 999px; background: radial-gradient(circle at 35% 35%, #5b6d63, #051F20 72%); border: 2.5px solid #8EB69B; box-shadow: inset 0 2px 3px rgba(0,0,0,0.7), 0 2px 4px rgba(0,0,0,0.2); }}
        .pin-card-inner {{ position: relative; background: {pin_inner_bg}; border-radius: 15px; padding: 18px 20px; overflow: hidden; border: 1px solid {glass_border}; }}
        .halftone-bg-svg {{ position: absolute; inset: 0; width: 100%; height: 100%; color: {halftone_col}; opacity: 0.13; pointer-events: none; z-index: 0; }}
        .pin-content {{ position: relative; z-index: 2; }}
        .pin-num {{ font-size: 0.85rem; font-weight: 800; color: {accent_color}; letter-spacing: 0.04em; margin-bottom: 2px; }}
        .pin-dept {{ font-size: 1.05rem; font-weight: 800; color: {text_main}; margin-bottom: 4px; }}
        .pin-stu {{ font-size: 0.96rem; font-weight: 700; color: {text_main}; }}
        .pin-meta {{ font-size: 0.76rem; color: {text_muted}; margin-bottom: 8px; }}
        .pin-score-pill {{ display: inline-block; background: {cta_bg}; color: {cta_fg}; border-radius: 999px; padding: 4px 12px; font-size: 0.78rem; font-weight: 700; }}

        /* Responsive zig-zag College & Department Topper cards.
           Keep the pinned-card design on phones while preventing horizontal clipping. */
        @media (max-width: 800px) {{
            .topper-flight-stage {{
                width: 100%; max-width: 100%; padding: 22px 0 14px; margin: 0 auto;
                overflow: visible; box-sizing: border-box;
            }}
            .flight-path-svg {{
                display: block !important; width: 96%; height: calc(100% - 70px);
                top: 54px; opacity: .32;
            }}
            #stems-paper-plane {{
                display: block !important; width: 42px; height: 42px;
                margin-left: -21px; top: 0; opacity: .9;
            }}
            .pin-card-wrap {{
                width: 78% !important; max-width: 78% !important;
                margin-bottom: 28px !important; box-sizing: border-box;
            }}
            .pin-card-wrap.pin-hero {{
                width: 88% !important; max-width: 88% !important;
                margin: 0 auto 34px auto !important; transform: rotate(-1deg) !important;
            }}
            .pin-card-wrap.pin-right {{
                margin-left: 18% !important; transform: rotate(1.8deg) !important;
            }}
            .pin-card-wrap.pin-left {{
                margin-left: 2% !important; transform: rotate(-1.8deg) !important;
            }}
            .pin-card-outer {{ width: 100%; box-sizing: border-box; padding: 8px; border-radius: 18px; }}
            .pin-card-inner {{ padding: 15px 14px; border-radius: 13px; }}
            .pin-num {{ font-size: .75rem; line-height: 1.4; }}
            .pin-dept {{ font-size: .98rem; overflow-wrap: anywhere; }}
            .pin-stu {{ font-size: .94rem; overflow-wrap: anywhere; }}
            .pin-meta {{ font-size: .72rem; line-height: 1.5; overflow-wrap: anywhere; }}
            .pin-score-pill {{ font-size: .75rem; white-space: normal; }}
        }}
        @media (max-width: 380px) {{
            .pin-card-wrap {{ width: 84% !important; max-width: 84% !important; }}
            .pin-card-wrap.pin-right {{ margin-left: 14% !important; }}
            .pin-card-inner {{ padding: 13px 11px; }}
            .pin-meta {{ font-size: .68rem; }}
        }}

        /* Home Footer (Above College Outline) */
        .stems-footer-wrap {{
            margin-top: 2.4rem;
            background: {footer_bg};
            backdrop-filter: blur(24px) saturate(155%);
            -webkit-backdrop-filter: blur(24px) saturate(155%);
            border: 1px solid {glass_border};
            border-radius: 22px;
            padding: 24px 28px 18px 28px;
            box-shadow: 0 20px 48px {shadow_col};
        }}
        .footer-grid {{
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 22px;
            padding-bottom: 16px;
            border-bottom: 1px solid {glass_border};
        }}
        .footer-brand {{ font-size: 1.08rem; font-weight: 800; color: {text_main}; margin-bottom: 6px; }}
        .footer-title {{ font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.06em; color: {accent_color}; font-weight: 700; margin-bottom: 8px; }}
        .footer-text {{ font-size: 0.82rem; color: {text_muted}; line-height: 1.55; }}
        .footer-bottom {{
            padding-top: 12px; display: flex; flex-wrap: wrap;
            justify-content: space-between; align-items: center; gap: 10px;
            font-size: 0.76rem; color: {text_muted};
        }}

        /* Bento Student Dashboard */
        .bento-hero-card {{
            background: linear-gradient(135deg, #051F20 0%, #163832 52%, #235347 100%);
            color: #ffffff; border-radius: 22px; padding: 22px 24px;
            box-shadow: 0 18px 42px rgba(5,31,32,0.28); border: 1px solid rgba(142,182,155,0.35);
            min-height: 210px; display: flex; flex-direction: column; justify-content: space-between;
        }}
        .bento-hero-card * {{ color: #ffffff !important; }}
        .bento-card {{ background: {bento_card_bg}; border: 1px solid {glass_border}; border-radius: 20px; padding: 18px 20px; box-shadow: 0 12px 28px {shadow_col}; margin-bottom: 14px; }}
        .metric-graph-card {{
            min-height: 142px; position: relative; overflow: hidden;
            background-image: linear-gradient(110deg, rgba(35,83,71,.13), transparent 68%),
                repeating-linear-gradient(0deg, transparent 0 25px, rgba(142,182,155,.10) 26px),
                repeating-linear-gradient(90deg, transparent 0 25px, rgba(142,182,155,.08) 26px);
            border-left: 4px solid #235347;
        }}
        .bento-rail-card {{ background: {bento_shell_bg}; border: 1px solid {glass_border}; border-radius: 20px; padding: 18px 14px; box-shadow: 0 12px 28px {shadow_col}; }}
        .bento-avatar {{ width: 52px; height: 52px; border-radius: 999px; background: linear-gradient(135deg, #163832, #235347); color: #ffffff !important; font-weight: 800; font-size: 1.1rem; display: flex; align-items: center; justify-content: center; margin-bottom: 10px; border: 2px solid #8EB69B; }}
        .activity-row {{ display: flex; align-items: center; justify-content: space-between; padding: 9px 0; border-bottom: 1px solid {df_border}; gap: 8px; }}
        .activity-row:last-child {{ border-bottom: none; }}
        .act-icon-up {{ width: 30px; height: 30px; border-radius: 10px; background: rgba(34,197,94,0.16); color: #16a34a; display: inline-flex; align-items: center; justify-content: center; font-weight: 800; font-size: 0.85rem; }}
        .act-icon-mid {{ width: 30px; height: 30px; border-radius: 10px; background: rgba(142,182,155,0.28); color: {accent_color}; display: inline-flex; align-items: center; justify-content: center; font-weight: 800; font-size: 0.85rem; }}
        .act-icon-low {{ width: 30px; height: 30px; border-radius: 10px; background: rgba(239,68,68,0.16); color: #ef4444; display: inline-flex; align-items: center; justify-content: center; font-weight: 800; font-size: 0.85rem; }}

        /* Access Portals */
        .st-key-glass_card_1, .st-key-glass_card_2, .st-key-glass_card_3 {{
            background: {card_bg} !important; backdrop-filter: blur(26px) saturate(160%) !important;
            border: 1px solid {glass_border} !important; border-radius: 22px !important; padding: 26px 22px 22px 22px !important; box-shadow: 0 24px 54px {shadow_col} !important;
        }}
        .st-key-glass_card_2 {{ border: 1px solid {card_border} !important; box-shadow: 0 28px 64px {shadow_col} !important; }}
        .glass-card-sub {{ font-size: 0.8rem; font-weight: 500; color: {text_muted}; margin-bottom: 8px; }}
        .glass-card-big {{ font-size: 2.15rem; font-weight: 700; letter-spacing: -0.03em; color: {text_main}; line-height: 1.1; margin-bottom: 16px; }}
        .glass-card-big span {{ font-size: 0.95rem; font-weight: 500; color: {text_muted}; }}
        .glass-divider {{ height: 1px; background: {glass_border}; margin: 0 -22px 18px -22px; }}
        .check-list {{ display: flex; flex-direction: column; gap: 12px; margin-bottom: 22px; min-height: 158px; }}
        .check-item {{ display: flex; align-items: center; gap: 10px; font-size: 0.81rem; color: {text_muted}; line-height: 1.3; }}
        .check-item strong {{ color: {text_main}; font-weight: 600; }}
        .check-icon {{ width: 20px; height: 20px; min-width: 20px; border-radius: 999px; background: rgba(142,182,155,0.22); border: 1px solid {glass_border}; display: inline-flex; align-items: center; justify-content: center; font-size: 0.65rem; color: {text_main}; }}
        .ent-kicker {{ font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.07em; color: {accent_color}; font-weight: 700; margin-bottom: 6px; }}
        .ent-title {{ font-size: 1.32rem; font-weight: 700; color: {text_main}; margin-bottom: 6px; }}
        .arch-divider {{ display: flex; align-items: center; justify-content: center; margin: 1.9rem 0 1.25rem 0; position: relative; }}
        .arch-divider::before {{ content: ""; position: absolute; left: 0; right: 0; height: 1px; background: linear-gradient(90deg, transparent, {glass_border}, transparent); }}
        .arch-pill {{ position: relative; z-index: 1; background: {nav_bg}; backdrop-filter: blur(12px); border: 1px solid {nav_border}; border-radius: 999px; padding: 5px 18px; font-size: 0.75rem; color: {text_main}; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; }}
        .policy-card {{ background: {card_bg}; backdrop-filter: blur(20px); border: 1px solid {card_border}; border-radius: 18px; padding: 18px; height: 100%; }}
        .policy-title {{ font-size: 0.95rem; font-weight: 700; color: {text_main}; margin-bottom: 6px; }}
        .policy-body {{ font-size: 0.82rem; color: {text_muted}; line-height: 1.55; }}
        .t-class {{ font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.05em; color: {accent_color}; font-weight: 700; margin-bottom: 6px; }}

        /* Themed Dataframe */
        .themed-df-wrap {{ width: 100%; overflow: auto; background: {df_wrap_bg}; border: 1px solid {glass_border}; border-radius: 16px; box-shadow: 0 12px 30px {shadow_col}; }}
        .themed-df-table {{ width: 100%; border-collapse: collapse; font-size: 0.83rem; color: {df_cell_fg}; text-align: left; }}
        .themed-df-table thead th {{ position: sticky; top: 0; z-index: 3; background: {df_head_bg}; color: {df_head_fg}; font-weight: 700; font-size: 0.73rem; text-transform: uppercase; letter-spacing: 0.04em; padding: 12px 14px; border-bottom: 1px solid {df_border}; white-space: nowrap; }}
        .themed-df-table tbody td {{ padding: 10px 14px; border-bottom: 1px solid {df_border}; white-space: nowrap; color: {df_cell_fg}; }}
        .themed-df-table tbody tr:nth-child(even) {{ background: {df_row_alt}; }}
        .themed-df-table tbody tr:hover {{ background: {df_row_hover}; }}
        .code-pill {{ background: {code_bg}; border: 1px solid {glass_border}; border-radius: 6px; padding: 2px 7px; font-size: 0.78rem; color: {code_fg}; font-weight: 600; }}
        .badge-rank {{ background: rgba(142,182,155,0.26); border-radius: 999px; padding: 2px 9px; font-weight: 700; font-size: 0.75rem; color: {text_main}; }}
        .badge-info {{ color: {accent_color}; font-weight: 700; }}
        .badge-paid {{ background: rgba(22,163,74,0.18); color: #16a34a; border: 1px solid rgba(22,163,74,0.42); border-radius: 999px; padding: 2px 10px; font-size: 0.75rem; font-weight: 700; }}
        .badge-unpaid {{ background: rgba(220,38,38,0.16); color: #ef4444; border: 1px solid rgba(239,68,68,0.42); border-radius: 999px; padding: 2px 10px; font-size: 0.75rem; font-weight: 700; }}

        /* Inputs, Selectboxes & Green Buttons */
        div[data-testid="stTextInputRootElement"], div[data-testid="stNumberInputContainer"],
        div[data-baseweb="input"], div[data-baseweb="base-input"] {{
            background-color: {input_bg} !important; border: 1px solid {input_border} !important; border-radius: 12px !important; color: {input_text_col} !important;
        }}
        div[data-baseweb="input"] > div, div[data-baseweb="base-input"] > div {{ background-color: transparent !important; border: none !important; }}
        div[data-baseweb="input"] input, div[data-baseweb="base-input"] input,
        [data-testid="stTextInput"] input, [data-testid="stNumberInput"] input,
        [data-testid="stDateInput"] input, [data-testid="stTimeInput"] input {{
            background-color: transparent !important; color: {input_text_col} !important; -webkit-text-fill-color: {input_text_col} !important; caret-color: {input_text_col} !important;
        }}
        div[data-baseweb="input"] input::placeholder, div[data-baseweb="base-input"] input::placeholder {{
            color: {placeholder_col} !important; -webkit-text-fill-color: {placeholder_col} !important; opacity: 1 !important;
        }}
        div[data-baseweb="input"] input:disabled {{ opacity: 0.85 !important; color: {input_text_col} !important; -webkit-text-fill-color: {input_text_col} !important; }}
        div[data-baseweb="input"] button, [data-testid="stNumberInput"] button {{ background-color: transparent !important; color: {input_text_col} !important; border: none !important; }}
        div[data-baseweb="input"] button svg, [data-testid="stNumberInput"] button svg {{ fill: {input_text_col} !important; color: {input_text_col} !important; }}

        [data-testid="stFileUploaderDropzone"], section[data-testid="stFileUploaderDropzone"] {{
            background-color: {uploader_bg} !important; border: 1.5px dashed {input_border} !important; border-radius: 14px !important; color: {text_main} !important;
        }}
        [data-testid="stFileUploaderDropzone"] *, [data-testid="stFileUploaderDropzone"] small, [data-testid="stFileUploaderDropzone"] span,
        [data-testid="stFileUploaderFile"], [data-testid="stFileUploaderFile"] * {{ color: {text_main} !important; }}
        [data-testid="stFileUploaderDropzone"] button {{ background-color: {cta_bg} !important; border: none !important; border-radius: 999px !important; }}
        [data-testid="stFileUploaderDropzone"] button, [data-testid="stFileUploaderDropzone"] button * {{ color: {cta_fg} !important; }}

        div[data-testid="stSelectbox"] div[data-baseweb="select"] > div, div[data-baseweb="select"] > div {{
            background-color: #235347 !important; border: 1px solid #8EB69B !important; border-radius: 12px !important; color: #ffffff !important;
        }}
        div[data-testid="stSelectbox"] div[data-baseweb="select"] > div *, div[data-baseweb="select"] > div * {{ color: #ffffff !important; background-color: transparent !important; }}
        div[data-testid="stSelectbox"] svg, div[data-baseweb="select"] svg {{ fill: #ffffff !important; color: #ffffff !important; }}
        div[data-baseweb="popover"] > div, div[data-baseweb="popover"] ul[role="listbox"], ul[data-baseweb="menu"] {{ background-color: #163832 !important; border: 1px solid #8EB69B !important; }}
        div[data-baseweb="popover"] li[role="option"], ul[data-baseweb="menu"] li {{ background-color: #163832 !important; color: #ffffff !important; }}
        div[data-baseweb="popover"] li[role="option"]:hover, div[data-baseweb="popover"] li[role="option"][aria-selected="true"], ul[data-baseweb="menu"] li:hover {{ background-color: #235347 !important; color: #ffffff !important; }}

        [data-baseweb="tab"], [data-baseweb="tab"] * {{ color: {text_main} !important; }}
        [data-baseweb="tab-highlight"] {{ background-color: {accent_color} !important; }}
        [data-testid="stCheckbox"] label, [data-testid="stCheckbox"] p,
        [data-testid="stRadio"] label, [data-testid="stRadio"] p {{ color: {text_main} !important; }}
        [data-testid="stExpander"] {{ background: {nav_bg} !important; border: 1px solid {glass_border} !important; border-radius: 16px !important; }}
        [data-testid="stExpander"] summary, [data-testid="stExpander"] summary * {{ color: {text_main} !important; }}
        [data-testid="stExpander"] summary svg {{ fill: {text_main} !important; }}

        [data-testid="stFormSubmitButton"] button, button[kind="primary"], [data-testid="stBaseButton-primary"] {{
            background: {cta_bg} !important; border-radius: 999px !important; border: none !important; font-weight: 600 !important; padding: 0.5rem 1.4rem !important;
        }}
        [data-testid="stFormSubmitButton"] button, [data-testid="stFormSubmitButton"] button *,
        button[kind="primary"], button[kind="primary"] *,
        [data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primary"] * {{ color: {cta_fg} !important; }}
        /* Student Login submit button: keep contrast correct in both themes */
        .st-key-student_bento_panel [data-testid="stFormSubmitButton"] button,
        .st-key-student_bento_panel [data-testid="stFormSubmitButton"] button:hover,
        .st-key-student_bento_panel [data-testid="stFormSubmitButton"] button:focus,
        .st-key-student_bento_panel [data-testid="stFormSubmitButton"] button:active {{
            background: {cta_bg} !important;
            background-color: {cta_bg} !important;
            border: 1px solid {cta_bg} !important;
            color: {cta_fg} !important;
            -webkit-text-fill-color: {cta_fg} !important;
            opacity: 1 !important;
            box-shadow: none !important;
        }}
        .st-key-student_bento_panel [data-testid="stFormSubmitButton"] button p,
        .st-key-student_bento_panel [data-testid="stFormSubmitButton"] button span,
        .st-key-student_bento_panel [data-testid="stFormSubmitButton"] button div {{
            color: {cta_fg} !important;
            -webkit-text-fill-color: {cta_fg} !important;
            opacity: 1 !important;
        }}
        [data-testid="stDownloadButton"] button, button[kind="secondary"], [data-testid="stBaseButton-secondary"] {{
            background: {sec_btn_bg} !important; border: 1px solid {sec_btn_border} !important; border-radius: 999px !important; font-weight: 600 !important;
        }}
        [data-testid="stDownloadButton"] button, [data-testid="stDownloadButton"] button *,
        button[kind="secondary"], button[kind="secondary"] *,
        [data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-secondary"] * {{ color: {sec_btn_fg} !important; }}

        .st-key-nav_cta button, .st-key-card2_btn button {{ background: {cta_bg} !important; border: none !important; }}
        .st-key-nav_cta button, .st-key-nav_cta button *, .st-key-card2_btn button, .st-key-card2_btn button * {{ color: {cta_fg} !important; }}
        .st-key-card1_btn button, .st-key-card3_btn button {{ background: {sec_btn_bg} !important; border: 1px solid {sec_btn_border} !important; }}
        .st-key-card1_btn button, .st-key-card1_btn button *, .st-key-card3_btn button, .st-key-card3_btn button * {{ color: {sec_btn_fg} !important; }}
        [data-testid="stForm"] {{ border: none !important; padding: 0 !important; }}

        @media (max-width: 640px) {{
            .block-container {{ padding-left: 0.85rem !important; padding-right: 0.85rem !important; }}
            .st-key-hero_behind_wrap {{ top: 76px !important; }}
            .st-key-event_glass_col, .st-key-liquid_panel {{ margin-top: 38px !important; }}
            .st-key-liquid_welcome, .st-key-liquid_panel, .st-key-event_glass_col {{ padding: 20px 16px !important; border-radius: 20px !important; }}
            .pin-card-wrap {{ width: 84% !important; }}
            .pin-card-wrap.pin-hero {{ width: 96% !important; }}
            .pin-card-wrap.pin-right {{ margin-left: 15% !important; transform: rotate(2deg) !important; }}
            .pin-card-wrap.pin-left {{ margin-left: 1% !important; transform: rotate(-2deg) !important; }}
            #stems-paper-plane {{ width: 52px; height: 52px; margin-left: -26px; }}
            .footer-grid {{ grid-template-columns: 1fr !important; gap: 14px !important; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_theme_css(st.session_state.page, st.session_state.theme_mode)

# ---------------------------------------------------------
# Sidebar navigation — Advanced campus management pages
# ---------------------------------------------------------
SIDEBAR_PAGES = {
    "Overview": "Home", "Student Login": "Student Login", "Manage Students": "Manage",
    "QR Attendance": "QR Attendance", "Transport": "Transport Management",
    "Library": "Library Management", "Inventory": "Inventory Management",
    "Timetable": "Timetable & Conflicts", "Reports": "Reports & Exports",
    "Alumni": "Alumni Management", "Academic Risk Alerts": "Academic Risk Alerts",
}
with st.sidebar:
    st.markdown(
        f"<div style='display:flex;align-items:center;gap:12px;padding:8px 4px 20px'>"
        f"<img src='data:image/png;base64,{SIDEBAR_ICON_B64}' style='width:52px;height:52px;object-fit:contain;border-radius:15px;background:rgba(227,243,230,.08);padding:2px;flex:0 0 auto'/>"
        f"<div><div style='font-size:19px;font-weight:800;line-height:1.1'>Campus Workspace</div>"
        f"<div style='font-size:10px;color:#8EB69B;margin-top:5px;line-height:1.35'>Student Evaluation<br>&amp; Management</div></div></div>",
        unsafe_allow_html=True,
    )
    selected_nav = st.radio("WORKSPACE", list(SIDEBAR_PAGES.keys()), index=list(SIDEBAR_PAGES.values()).index(st.session_state.page) if st.session_state.page in SIDEBAR_PAGES.values() else 0, label_visibility="visible")
    if SIDEBAR_PAGES[selected_nav] != st.session_state.page:
        st.session_state.page = SIDEBAR_PAGES[selected_nav]
        st.rerun()
    st.markdown("<div style='margin-top:30px;padding:14px;border:1px solid rgba(142,182,155,.22);border-radius:14px;font-size:11px;color:#BFD8C5'>A smarter campus, one workspace.</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# Top Bar: Centered Slidable Navbar + Right-Corner Theme Toggle
# ---------------------------------------------------------
with safe_container("header_row"):
    _, nav_col, theme_col = safe_columns([0.8, 4.4, 0.8], vertical_alignment="center")
    with nav_col:
        with safe_container("top_navbar"):
            c_logo, c_home, c_stu, c_mng, c_cta = safe_columns([0.5, 0.95, 1.45, 1.0, 1.4], vertical_alignment="center")
            with c_logo:
                if st.button("✦", key="nav_logo", help="STEMS Home"):
                    st.session_state.page = "Home"
                    st.rerun()
            with c_home:
                if st.button("Home", key="nav_home"):
                    st.session_state.page = "Home"
                    st.rerun()
            with c_stu:
                if st.button("Student Login", key="nav_student"):
                    st.session_state.page = "Student Login"
                    st.rerun()
            with c_mng:
                if st.button("Manage", key="nav_manage"):
                    st.session_state.page = "Manage"
                    st.rerun()
            with c_cta:
                if st.button("Check Result", key="nav_cta"):
                    st.session_state.page = "Student Login"
                    st.rerun()

    with theme_col:
        with safe_container("theme_toggle_wrap"):
            is_light = st.session_state.theme_mode == "light"
            appearance_icon = "☀️" if is_light else "🌙"
            if st.button(appearance_icon, key="theme_btn", help=("Switch to dark appearance" if is_light else "Switch to light appearance")):
                st.session_state.theme_mode = "dark" if is_light else "light"
                st.rerun()


def render_stems_hero() -> None:
    with safe_container("hero_behind_wrap"):
        st.markdown('<div class="stems-hero-title">STEMS</div>', unsafe_allow_html=True)



# Advanced management page helpers
def require_admin_access() -> bool:
    if st.session_state.get("admin_authenticated", False):
        return True
    st.warning("This workspace is available to authorized faculty and administrators.")
    if st.button("Open Student Management Login", type="primary", key=f"gate_{st.session_state.page}"):
        st.session_state.page = "Manage"
        st.rerun()
    return False


def get_all_students_for_tools():
    frames = []
    for cname in CLASS_CONFIG:
        df = fetch_class_df(cname)
        if not df.empty:
            df = df.copy()
            df["class_name"] = cname
            frames.append(df)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def page_header(kicker: str, title: str, subtitle: str, icon: str):
    st.markdown(f"<div class='welcome-badge'>{icon} &nbsp; {html.escape(kicker)}</div><h1 style='font-size:2.1rem;margin:4px 0'>{html.escape(title)}</h1><p style='opacity:.72;margin-top:0'>{html.escape(subtitle)}</p>", unsafe_allow_html=True)



# ---------------------------------------------------------
# PAGE 1: HOME PAGE
# ---------------------------------------------------------
if st.session_state.page == "Home":
    render_stems_hero()

    active_events = fetch_active_events()
    with safe_container("event_glass_col"):
        ev_head_l, ev_head_r = safe_columns([3, 1.2], vertical_alignment="center")
        with ev_head_l:
            st.markdown('<div class="ent-kicker">Campus Highlight &bull; Timed Showcase</div><div class="ent-title" style="margin-bottom:2px;">College Event Gallery</div>', unsafe_allow_html=True)
        with ev_head_r:
            st.caption(f"{len(active_events)} Active Event(s)")

        if active_events:
            ev_cols = safe_columns(min(len(active_events), 2), gap="medium")
            for idx, ev in enumerate(active_events[:2]):
                with ev_cols[idx]:
                    b64 = base64.b64encode(ev["image_blob"]).decode("ascii")
                    exp_dt = datetime.fromisoformat(ev["expires_at"])
                    remaining = exp_dt - datetime.now()
                    hrs_left = max(0, int(remaining.total_seconds() // 3600))
                    mins_left = max(0, int((remaining.total_seconds() % 3600) // 60))
                    st.markdown(
                        f'<div style="border:1px solid rgba(35,83,71,0.28);border-radius:16px;overflow:hidden;margin-bottom:8px;">'
                        f'<img src="data:{ev["mime_type"]};base64,{b64}" style="width:100%;max-height:240px;object-fit:cover;display:block;" /></div>'
                        f'<div style="font-weight:700;font-size:0.95rem;">{html.escape(ev["title"])}</div>'
                        f'<div style="font-size:0.8rem;opacity:0.85;margin-bottom:4px;">{html.escape(ev["caption"] or "")}</div>'
                        f'<div style="font-size:0.72rem;opacity:0.75;">⏳ Auto-deletes in {hrs_left}h {mins_left}m (Expires {exp_dt.strftime("%d/%m/%Y %H:%M")})</div>',
                        unsafe_allow_html=True,
                    )
                    if st.button("Delete Event Photo", key=f"del_ev_{ev['id']}"):
                        delete_event_photo(ev["id"])
                        notify("Event photo deleted.", icon="🗑️")
                        st.rerun()
        else:
            st.caption("No active college event photo uploaded right now. Normal campus view active.")

        with st.expander("Upload / Schedule Timed College Event Photo", expanded=False):
            with st.form("event_upload_form"):
                u1, u2 = safe_columns(2)
                with u1:
                    ev_title = st.text_input("Event Title *", placeholder="e.g., Annual Commerce & Tech Fest 2026")
                    ev_caption = st.text_input("Short Caption", placeholder="e.g., Main Auditorium • 10:00 AM")
                with u2:
                    duration_choice = st.selectbox("Auto-Delete After", ["1 Hour", "6 Hours", "24 Hours", "3 Days", "7 Days", "Custom Date & Time"], index=2)
                    custom_dt = None
                    if duration_choice == "Custom Date & Time":
                        cd1, cd2 = safe_columns(2)
                        with cd1:
                            c_date = st.date_input("Expiry Date", value=(datetime.now() + timedelta(days=1)).date())
                        with cd2:
                            c_time = st.time_input("Expiry Time", value=datetime.now().time())
                        custom_dt = datetime.combine(c_date, c_time)

                uploaded_img = st.file_uploader("Upload Event Photo (PNG, JPG, WEBP) *", type=["png", "jpg", "jpeg", "webp"])
                if st.form_submit_button("Publish Event Photo", type="primary"):
                    if not ev_title.strip() or uploaded_img is None:
                        st.error("Please provide an Event Title and upload an image file.")
                    else:
                        dur_map = {"1 Hour": 1, "6 Hours": 6, "24 Hours": 24, "3 Days": 72, "7 Days": 168}
                        exp_at = datetime.now() + timedelta(hours=dur_map[duration_choice]) if duration_choice in dur_map else (custom_dt if custom_dt and custom_dt > datetime.now() else datetime.now() + timedelta(hours=1))
                        save_event_photo(ev_title, ev_caption, uploaded_img.getvalue(), uploaded_img.type or "image/jpeg", exp_at)
                        notify("Event photo published with auto-delete timer!", icon="📸")
                        st.rerun()

    st.write("")
    overall_topper, class_toppers, total_students = fetch_college_toppers()
    with safe_container("liquid_welcome"):
        st.markdown(
            f'<div style="display:flex;align-items:center;gap:14px;margin-bottom:12px">'
            f'<img src="data:image/png;base64,{SIDEBAR_ICON_B64}" alt="Campus logo" style="width:58px;height:58px;object-fit:contain;border-radius:17px;padding:4px;background:rgba(142,182,155,.13);border:1px solid rgba(142,182,155,.35)"/>'
            f'<div><div class="welcome-badge">Morazha Campus &bull; Academic Portal &bull; {total_students} Students</div>'
            f'<div style="font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;opacity:.72;margin-top:5px">Student Evaluation &amp; Management System</div></div></div>'
            f'<h1 class="welcome-heading">Welcome to STEMS</h1>'
            f'<p class="welcome-sub"><strong>Student Evaluation &amp; Management System</strong> — A unified emerald liquid-glass academic portal for '
            f'tracking semester-wise examination results (Sem 1–6), fee payment status, visual performance analytics, '
            f'and department toppers across all {len(CLASS_CONFIG)} departments.</p>',
            unsafe_allow_html=True,
        )

    # Toppers Section: Plane starts on top of Karthik BCA and stops at Psychology Student
    st.markdown('<div class="arch-divider"><span class="arch-pill">College &amp; Department Toppers</span></div>', unsafe_allow_html=True)

    pin_cards_html = []
    if overall_topper:
        pin_cards_html.append(
            f'<div id="topper-card-start" class="pin-card-wrap pin-hero">'
            f'<div class="pin-card-outer"><div class="pin-grommet"></div>'
            f'<div class="pin-card-inner">{HALFTONE_BG_SVG}<div class="pin-content">'
            f'<div class="pin-num">🏆 00 &bull; OVERALL COLLEGE TOPPER</div>'
            f'<div class="pin-dept">{html.escape(overall_topper["class_name"])}</div>'
            f'<div class="pin-stu" style="font-size:1.22rem;">{html.escape(overall_topper["student_name"])}</div>'
            f'<div class="pin-meta">Register No: {html.escape(overall_topper["register_no"])} &bull; Adm #{overall_topper["admission_no"]}</div>'
            f'<span class="pin-score-pill">{overall_topper["total"]} / {overall_topper["max_total"]} &bull; {overall_topper["percentage"]:.2f}%</span>'
            f'</div></div></div></div>'
        )

    if not overall_topper and not class_toppers:
        pin_cards_html.append(
            '<div class="pin-card-wrap pin-hero"><div class="pin-card-outer">'
            '<div class="pin-card-inner"><div class="pin-content">'
            '<div class="pin-dept">🏆 Topper information will appear here</div>'
            '<div class="pin-meta">No published student results are available yet.</div>'
            '</div></div></div></div>'
        )

    total_cls_top = len(class_toppers)
    for idx, topper in enumerate(class_toppers, start=1):
        side_cls = "pin-right" if idx % 2 == 1 else "pin-left"
        end_attr = ' id="topper-card-end"' if idx == total_cls_top else (
            ' id="topper-card-start"' if (not overall_topper and idx == 1) else ""
        )
        pin_cards_html.append(
            f'<div{end_attr} class="pin-card-wrap {side_cls}">'
            f'<div class="pin-card-outer"><div class="pin-grommet"></div>'
            f'<div class="pin-card-inner">{HALFTONE_BG_SVG}<div class="pin-content">'
            f'<div class="pin-num">{idx:02d} &bull; DEPARTMENT TOPPER</div>'
            f'<div class="pin-dept">{html.escape(topper["class_name"])}</div>'
            f'<div class="pin-stu">{html.escape(topper["student_name"])}</div>'
            f'<div class="pin-meta">Reg: {html.escape(topper["register_no"])} &bull; Adm #{topper["admission_no"]}</div>'
            f'<span class="pin-score-pill">{topper["total"]} / {topper["max_total"]} &bull; {topper["percentage"]:.1f}%</span>'
            f'</div></div></div></div>'
        )

    curved_trail_svg = (
        '<svg viewBox="0 0 600 1000" preserveAspectRatio="none" class="flight-path-svg">'
        '<path d="M300,10 C470,90 480,170 300,240 C120,310 120,390 300,470 C470,540 470,640 300,710 C130,780 130,880 300,975" '
        'fill="none" stroke="currentColor" stroke-width="3" stroke-dasharray="10 10" stroke-linecap="round"/>'
        '</svg>'
    )

    stage_html = (
        f'<div id="topper-flight-stage" class="topper-flight-stage">'
        f'{curved_trail_svg}'
        f'<div id="stems-paper-plane">{PAPER_PLANE_SVG}</div>'
        f'{"".join(pin_cards_html)}'
        f'</div>'
    )
    st.markdown(stage_html, unsafe_allow_html=True)

    components.html(
        """
        <script>
        (function() {
            try {
                const pWin = window.parent;
                const pDoc = pWin.document;
                const setupFlight = () => {
                    const stage = pDoc.getElementById("topper-flight-stage");
                    const plane = pDoc.getElementById("stems-paper-plane");
                    const startCard = pDoc.getElementById("topper-card-start");
                    const endCard = pDoc.getElementById("topper-card-end");
                    if (!stage || !plane || !startCard || !endCard) return;
                    plane.style.animation = "none";

                    const updatePlane = () => {
                        const stageRect = stage.getBoundingClientRect();
                        const startRect = startCard.getBoundingClientRect();
                        const endRect = endCard.getBoundingClientRect();
                        const vh = pWin.innerHeight || 800;

                        const stageCenterX = stageRect.left + stageRect.width / 2;
                        const startX = (startRect.left + startRect.width / 2) - stageCenterX;
                        const startY = (startRect.top - stageRect.top) - 16;

                        const endX = (endRect.left + endRect.width / 2) - stageCenterX;
                        const endY = (endRect.top - stageRect.top) + (endRect.height * 0.45);

                        const travelSpan = Math.max(120, endY - startY);
                        const rawT = ((vh * 0.46) - (stageRect.top + startY)) / travelSpan;
                        const t = Math.max(0, Math.min(1, rawT));

                        const yBase = startY + t * travelSpan - 28;
                        const baseX = startX * (1 - t) + endX * t;
                        const amp = Math.min(185, stageRect.width * 0.24);
                        const envelope = Math.sin(t * Math.PI);
                        let x = baseX + Math.sin(t * Math.PI * 5.0) * amp * envelope;
                        let y = yBase;
                        let loopRot = 0;

                        // Full 360-degree loop-the-loop mid-flight (t between 0.34 and 0.64)
                        if (t > 0.34 && t < 0.64) {
                            const lp = (t - 0.34) / 0.30;
                            const rad = Math.min(54, stageRect.width * 0.08);
                            x += Math.sin(lp * Math.PI * 2) * rad;
                            y += (1 - Math.cos(lp * Math.PI * 2)) * -rad * 0.45;
                            loopRot = lp * 360;
                        }

                        const bank = Math.cos(t * Math.PI * 5.0) * 26 * envelope;
                        const totalRot = 135 - bank + loopRot;
                        plane.style.transform = "translate3d(" + x.toFixed(1) + "px, " + y.toFixed(1) + "px, 0) rotate(" + totalRot.toFixed(1) + "deg)";
                    };

                    if (pWin.__stemsFlightScrollHandler) {
                        pWin.removeEventListener("scroll", pWin.__stemsFlightScrollHandler, true);
                    }
                    let ticking = false;
                    pWin.__stemsFlightScrollHandler = () => {
                        if (!ticking) {
                            ticking = true;
                            pWin.requestAnimationFrame(() => {
                                updatePlane();
                                ticking = false;
                            });
                        }
                    };
                    pWin.addEventListener("scroll", pWin.__stemsFlightScrollHandler, true);
                    pWin.addEventListener("resize", pWin.__stemsFlightScrollHandler);
                    updatePlane();
                };
                setTimeout(setupFlight, 90);
            } catch (err) {}
        })();
        </script>
        """,
        height=0,
    )

    # Access Portals (3-Card Layout)
    st.markdown('<div class="arch-divider"><span class="arch-pill">Access Portals</span></div>', unsafe_allow_html=True)
    with safe_container("cards_row_wrap"):
        c1, c2, c3 = safe_columns(3, gap="medium")
        with c1:
            with safe_container("glass_card_1"):
                st.markdown(
                    f'<div class="glass-card-sub">Campus Cohort</div><div class="glass-card-big">{total_students} <span>students</span></div>'
                    f'<div class="glass-divider"></div><div class="check-list">'
                    f'<div class="check-item"><span class="check-icon">✓</span><span><strong>{len(CLASS_CONFIG)} Dedicated Tables</strong> by Class</span></div>'
                    f'<div class="check-item"><span class="check-icon">✓</span><span>Admission Nos from <strong>5000+</strong></span></div>'
                    f'<div class="check-item"><span class="check-icon">✓</span><span>Semesters 1–6 Exam Records</span></div>'
                    f'<div class="check-item"><span class="check-icon">✓</span><span>Fee Status (<strong>Paid / Unpaid</strong>)</span></div>'
                    f'<div class="check-item"><span class="check-icon">✓</span><span>DOB + Register No Security</span></div></div>',
                    unsafe_allow_html=True,
                )
                if st.button("Explore Topper Marks", key="card1_btn"):
                    if overall_topper:
                        st.session_state.student_reg_no = overall_topper["register_no"]
                        st.session_state.student_dob = overall_topper["dob"]
                        st.session_state.stu_reg_input = overall_topper["register_no"]
                        st.session_state.stu_dob_input = overall_topper["dob"]
                    st.session_state.page = "Student Login"
                    st.rerun()
        with c2:
            with safe_container("glass_card_2"):
                st.markdown(
                    '<div class="glass-card-sub">Student Portal</div><div class="glass-card-big">Student <span>login</span></div>'
                    '<div class="glass-divider"></div><div class="check-list">'
                    '<div class="check-item"><span class="check-icon">✓</span><span>Sign in via <strong>Register No &amp; DOB</strong></span></div>'
                    '<div class="check-item"><span class="check-icon">✓</span><span>Bento Analytics Workspace</span></div>'
                    '<div class="check-item"><span class="check-icon">✓</span><span>Line, Bar, Gauge &amp; Pie Charts</span></div>'
                    '<div class="check-item"><span class="check-icon">✓</span><span>Interactive <strong>What-If Simulator</strong></span></div>'
                    '<div class="check-item"><span class="check-icon">✓</span><span>Personalized <strong>Path Analysis</strong></span></div></div>',
                    unsafe_allow_html=True,
                )
                if st.button("Student Login", key="card2_btn"):
                    st.session_state.page = "Student Login"
                    st.rerun()
        with c3:
            with safe_container("glass_card_3"):
                st.markdown(
                    '<div class="glass-card-sub">Faculty &amp; Admin</div><div class="glass-card-big">Manage <span>portal</span></div>'
                    '<div class="glass-divider"></div><div class="check-list">'
                    '<div class="check-item"><span class="check-icon">✓</span><span>Protected by <strong>Admin Password</strong></span></div>'
                    '<div class="check-item"><span class="check-icon">✓</span><span>Edit Adm No, DOB, Marks &amp; Info</span></div>'
                    '<div class="check-item"><span class="check-icon">✓</span><span>Insert Semesters 4, 5 &amp; 6 Marks</span></div>'
                    '<div class="check-item"><span class="check-icon">✓</span><span>Update <strong>Paid / Unpaid</strong> Status</span></div>'
                    '<div class="check-item"><span class="check-icon">✓</span><span>One-Click Class CSV Export</span></div></div>',
                    unsafe_allow_html=True,
                )
                if st.button("Manage", key="card3_btn"):
                    st.session_state.page = "Manage"
                    st.rerun()

    # Four-column homepage footer, styled after the supplied reference image.
    st.markdown(
        '<div class="stems-footer-wrap" style="padding:22px 26px 12px">'
        '<div class="footer-brand">✦ STEMS <span style="font-weight:500;opacity:.72">| Morazha Campus</span></div>'
        '<div class="footer-text">Explore the campus portal, academic services and student resources.</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    footer_groups = [
        ("ABOUT", [("Overview", "Home"), ("Student Login", "Student Login"), ("Manage Students", "Manage")]),
        ("SERVICES", [("QR Attendance", "QR Attendance"), ("Transport", "Transport Management"), ("Library", "Library Management"), ("Inventory", "Inventory Management")]),
        ("RESOURCES", [("Timetable", "Timetable & Conflicts"), ("Reports", "Reports & Exports"), ("Academic Risk Alerts", "Academic Risk Alerts")]),
        ("CONNECT", [("Alumni", "Alumni Management")]),
    ]
    with safe_container("home_footer_links"):
        footer_cols = st.columns(4, gap="large")
        for footer_col, (group_title, links) in zip(footer_cols, footer_groups):
            with footer_col:
                st.markdown(f"<div class='footer-title' style='margin:0 0 8px'>{group_title}</div>", unsafe_allow_html=True)
                for link_label, target_page in links:
                    if st.button(link_label, key=f"footer_link_{target_page}", use_container_width=True):
                        st.session_state.page = target_page
                        st.rerun()
    st.markdown(
        '<div class="footer-bottom" style="margin-top:16px;padding:14px 4px 0;border-top:1px solid rgba(142,182,155,.25)">'
        '<span>&copy; 2026 STEMS Morazha Academic Portal</span>'
        '<span>Student Results &bull; Faculty Console &bull; Campus Services</span></div>',
        unsafe_allow_html=True,
    )

    # Symmetrical Car-Free College Outline Directly Below the Footer
    st.markdown(f'<div class="college-outline-backdrop">{COLLEGE_OUTLINE_SVG}</div>', unsafe_allow_html=True)


# ---------------------------------------------------------
# PAGE 2: STUDENT LOGIN (Fixed Error Handling + Bento Dashboard)
# ---------------------------------------------------------
# ---------------------------------------------------------
# PAGE 2: STUDENT LOGIN (Phone-Style Bento Layout on Desktop & Mobile)
# ---------------------------------------------------------
elif st.session_state.page == "Student Login":
    # Keep the student sign-in workspace clean; no oversized STEMS background wordmark.

    with safe_container("student_bento_panel"):
        st.markdown(
            '<div class="welcome-badge">Student Portal &bull; Register No + Date of Birth</div>'
            '<h2 style="margin:0 0 6px 0;font-size:1.55rem;">Student Bento Workspace</h2>'
            '<p style="font-size:0.86rem;opacity:0.88;margin-bottom:1rem;">Sign in with your <strong>Register No</strong> and '
            '<strong>Date of Birth (DD/MM/YYYY)</strong> to open your mobile-style academic dashboard.</p>',
            unsafe_allow_html=True,
        )

        with st.form("student_login_form"):
            reg_input = st.text_input("Register No", placeholder="MO25BCAR000", key="stu_reg_input")
            dob_input = st.text_input("Date of Birth (DD/MM/YYYY)", placeholder="01/01/2000", key="stu_dob_input")
            submit_reg = st.form_submit_button("Submit", type="primary", **stretch_kw(st.form_submit_button))


        login_err_now = ""
        if submit_reg:
            cand_reg = re.sub(r"\s+", "", reg_input).upper()
            cand_dob = normalize_dob(dob_input)
            _, stu_chk, _, err_chk = find_student_by_reg_and_dob(cand_reg, cand_dob)
            if stu_chk is None:
                st.session_state.student_reg_no = ""
                st.session_state.student_dob = ""
                login_err_now = err_chk
            else:
                st.session_state.student_reg_no = cand_reg
                st.session_state.student_dob = cand_dob

        if login_err_now:
            st.error(login_err_now)

        if st.session_state.student_reg_no and st.session_state.student_dob:
            class_name, stu, class_df, _ = find_student_by_reg_and_dob(
                st.session_state.student_reg_no, st.session_state.student_dob
            )
            if stu is not None:
                cfg = CLASS_CONFIG[class_name]
                sem_records = fetch_student_semesters(class_name, stu["register_no"])
                available_sems = sorted(sem_records.keys())
                st.divider()

                if not available_sems:
                    st.warning("No semester records found yet.")
                else:
                    # 1. Mobile-Style Profile Header Card
                    initials = "".join(w[0] for w in str(stu["student_name"]).split()[:2]).upper()
                    st.markdown(
                        f'<div class="bento-card" style="display:flex;align-items:center;gap:14px;">'
                        f'<div class="bento-avatar" style="margin-bottom:0;flex-shrink:0;">{html.escape(initials)}</div>'
                        f'<div><div style="font-weight:800;font-size:1.08rem;">{html.escape(stu["student_name"])}</div>'
                        f'<div style="font-size:0.78rem;opacity:0.82;">{html.escape(class_name)} &bull; {html.escape(stu["year"])}</div>'
                        f'<div style="font-size:0.74rem;opacity:0.75;">DOB: {html.escape(str(stu["dob"]))} &bull; Email: {html.escape(stu["email"])}</div>'
                        f'</div></div>',
                        unsafe_allow_html=True,
                    )

                    if st.button("Switch Student", key="stu_clear_btn", **stretch_kw(st.button)):
                        st.session_state.student_reg_no = ""
                        st.session_state.student_dob = ""
                        st.session_state.stu_reg_input = ""
                        st.session_state.stu_dob_input = ""
                        st.rerun()

                    # 2. Controls & Horizontal Workspace Switcher
                    sem_choice = st.selectbox(
                        "Active Semester",
                        available_sems,
                        index=available_sems.index(3) if 3 in available_sems else len(available_sems) - 1,
                        format_func=lambda s: f"Semester {s} — {sem_records[s]['exam_period']}",
                    )
                    benchmark_mode = st.selectbox("Analysing Benchmark", ["Class Average", "Class Topper", "Distinction (75%)"])
                    stu_nav = st.radio(
                        "Workspace View",
                        ["Overview", "Analysing Tools", "All Semesters", "Edit Profile"],
                        horizontal=True,
                    )

                    cur_sem = sem_records[sem_choice]
                    cur_papers = cur_sem["papers"]
                    cur_total, cur_max = sum(m for _, m, _ in cur_papers), sum(mx for _, _, mx in cur_papers)
                    cur_pct = round((cur_total / cur_max) * 100, 2) if cur_max > 0 else 0.0
                    cur_pay = cur_sem["payment_status"]

                    cls_avgs, cls_maxs = fetch_class_semester_stats(class_name, sem_choice)
                    perf_rows = []
                    for idx, (pname, pmark, pmax) in enumerate(cur_papers):
                        cls_avg = cls_avgs[idx] if idx < len(cls_avgs) else 0.0
                        cls_top = cls_maxs[idx] if idx < len(cls_maxs) else float(pmax)
                        pct = round((pmark / pmax) * 100, 2) if pmax > 0 else 0.0
                        avg_pct = round((cls_avg / pmax) * 100, 2) if pmax > 0 else 0.0
                        top_pct = round((cls_top / pmax) * 100, 2) if pmax > 0 else 0.0
                        bench_pct = avg_pct if benchmark_mode == "Class Average" else (top_pct if benchmark_mode == "Class Topper" else 75.0)
                        bench_mark = round(cls_avg, 1) if benchmark_mode == "Class Average" else (int(cls_top) if benchmark_mode == "Class Topper" else round(pmax * 0.75, 1))
                        status = "Distinction" if pct >= 75 else "Good" if pct >= 55 else "Pass" if pmark >= 25 else "Alert (<25)"
                        perf_rows.append({"Paper": pname, "Marks": pmark, "Max Marks": pmax, "Your %": pct, "Class Avg": round(cls_avg, 1), "Class Avg %": avg_pct, "Bench %": bench_pct, "Bench Marks": bench_mark, "Status": status})
                    perf_df = pd.DataFrame(perf_rows)

                    sem_summary_rows = []
                    for s_num in available_sems:
                        sd = sem_records[s_num]
                        s_tot, s_max = sum(m for _, m, _ in sd["papers"]), sum(mx for _, _, mx in sd["papers"])
                        sem_summary_rows.append({"Semester": f"Sem {s_num}", "Exam Period": sd["exam_period"], "Total": f"{s_tot} / {s_max}", "percentage": round((s_tot / s_max) * 100, 2) if s_max > 0 else 0.0, "Payment": sd["payment_status"], "_tot": s_tot, "_max": s_max})

                    is_light = st.session_state.theme_mode == "light"
                    axis_lbl_col = "#163832" if is_light else "#8EB69B"
                    axis_title_col = "#051F20" if is_light else "#E3F3E6"
                    grid_col = "rgba(35,83,71,0.14)" if is_light else "rgba(142,182,155,0.16)"
                    c_primary = "#235347" if is_light else "#8EB69B"
                    c_secondary = "#8EB69B" if is_light else "#E3F3E6"
                    pie_stroke = "#E3F3E6" if is_light else "#051F20"
                    pie_palette = ["#051F20", "#235347", "#4f7c82", "#8EB69B", "#c97a57", "#d4a359"] if is_light else ["#8EB69B", "#E3F3E6", "#38bdf8", "#a78bfa", "#fbbf24", "#f472b6"]

                    if stu_nav == "Overview":
                        # Hero Emerald Academic ID Card
                        pay_pill = '<span style="background:rgba(34,197,94,0.25);padding:3px 10px;border-radius:999px;font-size:0.74rem;font-weight:700;">● Paid</span>' if cur_pay == "Paid" else '<span style="background:rgba(239,68,68,0.28);padding:3px 10px;border-radius:999px;font-size:0.74rem;font-weight:700;">● Unpaid</span>'
                        st.markdown(
                            f'<div class="bento-hero-card" style="margin-bottom:14px;">'
                            f'<div style="display:flex;justify-content:space-between;align-items:center;">'
                            f'<span style="font-size:0.75rem;opacity:0.85;letter-spacing:0.06em;">STEMS ACADEMIC ID</span>{pay_pill}</div>'
                            f'<div style="margin:12px 0;"><div style="font-size:1.2rem;font-weight:800;letter-spacing:0.04em;">{html.escape(stu["register_no"])}</div>'
                            f'<div style="font-size:0.82rem;opacity:0.85;">Admission No: #{int(stu["admission_no"])}</div></div>'
                            f'<div style="display:flex;justify-content:space-between;align-items:flex-end;">'
                            f'<div><div style="font-size:0.68rem;opacity:0.75;">CLASS RANK</div><div style="font-size:1.2rem;font-weight:800;">#{int(stu["rank"])} / {len(class_df)}</div></div>'
                            f'<div style="text-align:right;"><div style="font-size:0.68rem;opacity:0.75;">SEM {sem_choice} AGGREGATE</div><div style="font-size:1.2rem;font-weight:800;">{cur_pct:.1f}%</div></div>'
                            f'</div></div>',
                            unsafe_allow_html=True,
                        )

                        # Four-column semester summary (matching the supplied reference)
                        cls_avg_tot = round(perf_df["Class Avg"].sum(), 1)
                        delta_tot = round(cur_total - cls_avg_tot, 1)
                        delta_sign = f"+{delta_tot}" if delta_tot >= 0 else f"{delta_tot}"
                        cgpa_value = min(10.0, max(0.0, cur_pct / 10.0))
                        semester_passed = all(mark >= 25 for _, mark, _ in cur_papers)
                        result_label = "PASSED" if semester_passed else "FAILED"
                        result_color = "#16a34a" if semester_passed else "#dc2626"
                        metric_cols = safe_columns(4, gap="medium")
                        metric_items = [
                            ("SEM " + str(sem_choice) + " TOTAL", f"{cur_total} <small>/ {cur_max}</small>", f"{delta_sign} vs Class Avg"),
                            ("SEM " + str(sem_choice) + " %", f"{cur_pct:.2f}%", "Overall percentage"),
                            ("SEM " + str(sem_choice) + " CGPA", f"{cgpa_value:.2f} <small>/ 10</small>", "percentage"),
                            ("SEM " + str(sem_choice) + " CLASS RANK", f"#{int(stu['rank'])} <small>/ {len(class_df)}</small>", "Class position"),
                        ]
                        for metric_col, (metric_title, metric_value, metric_note) in zip(metric_cols, metric_items):
                            with metric_col:
                                st.markdown(
                                    f'<div class="bento-card metric-graph-card">'
                                    f'<div style="font-size:0.70rem;opacity:0.82;text-transform:uppercase;font-weight:700;letter-spacing:.06em;">{metric_title}</div>'
                                    f'<div style="font-size:1.65rem;font-weight:850;margin:12px 0 8px;">{metric_value}</div>'
                                    f'<div style="font-size:.72rem;opacity:.78;font-weight:700;">{metric_note}</div></div>',
                                    unsafe_allow_html=True,
                                )

                        # Full-width result/status strip below the four KPI columns
                        st.markdown(
                            f'<div class="bento-card" style="display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:76px;">'
                            f'<div><div style="font-size:.72rem;opacity:.72;text-transform:uppercase;font-weight:700;letter-spacing:.06em;">SEM {sem_choice} RESULT STATUS</div>'
                            f'<div style="font-size:.84rem;opacity:.78;margin-top:5px;">{"All subjects meet the 25-mark minimum." if semester_passed else "One or more subjects are below the 25-mark minimum."}</div></div>'
                            f'<div style="font-size:1.05rem;font-weight:850;letter-spacing:.08em;color:{result_color};background:{result_color}18;border:1px solid {result_color}55;border-radius:999px;padding:10px 24px;white-space:nowrap;">{result_label}</div>'
                            f'</div>',
                            unsafe_allow_html=True,
                        )

                        # Line Chart
                        st.markdown(f"##### 📈 Performance Curve vs {benchmark_mode}")
                        line_long = perf_df.melt(id_vars=["Paper", "Marks", "Max Marks"], value_vars=["Your %", "Bench %"], var_name="Series", value_name="Percentage")
                        line_chart = (
                            alt.Chart(line_long).mark_line(interpolate="monotone", point=alt.OverlayMarkDef(size=70), strokeWidth=3)
                            .encode(
                                x=alt.X("Paper:N", sort=list(perf_df["Paper"]), title=None, axis=alt.Axis(labelAngle=-15)),
                                y=alt.Y("Percentage:Q", scale=alt.Scale(domain=[0, 105]), title="Score (%)"),
                                color=alt.Color("Series:N", scale=alt.Scale(domain=["Your %", "Bench %"], range=[c_primary, c_secondary]), legend=alt.Legend(orient="top", title=None, labelColor=axis_title_col)),
                                tooltip=["Paper", "Series", "Percentage", "Marks", "Max Marks"],
                            )
                            .properties(height=250).configure(background="transparent").configure_view(stroke=None)
                            .configure_axis(labelColor=axis_lbl_col, titleColor=axis_title_col, gridColor=grid_col, domainColor=grid_col)
                        )
                        st.altair_chart(line_chart, **stretch_kw(st.altair_chart))

                        # Bar Chart
                        st.markdown(f"##### 📊 Paper Marks vs {benchmark_mode}")
                        bar_long = perf_df.melt(id_vars=["Paper", "Max Marks"], value_vars=["Marks", "Bench Marks"], var_name="Metric", value_name="Score")
                        bar_chart = (
                            alt.Chart(bar_long).mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
                            .encode(
                                x=alt.X("Paper:N", sort=list(perf_df["Paper"]), title=None, axis=alt.Axis(labelAngle=-15)),
                                y=alt.Y("Score:Q", title="Marks"), xOffset="Metric:N",
                                color=alt.Color("Metric:N", scale=alt.Scale(domain=["Marks", "Bench Marks"], range=[c_primary, c_secondary]), legend=alt.Legend(orient="top", title=None, labelColor=axis_title_col)),
                                tooltip=["Paper", "Metric", "Score", "Max Marks"],
                            )
                            .properties(height=270).configure(background="transparent").configure_view(stroke=None)
                            .configure_axis(labelColor=axis_lbl_col, titleColor=axis_title_col, gridColor=grid_col, domainColor=grid_col)
                        )
                        st.altair_chart(bar_chart, **stretch_kw(st.altair_chart))

                        # Pie Chart (Fixed: uses pie_stroke instead of undefined app_bg)
                        st.markdown("##### 🥧 Efficiency & Subject Share")
                        pie_df = perf_df.copy()
                        tot_sum = pie_df["Marks"].sum()
                        pie_df["Share %"] = ((pie_df["Marks"] / tot_sum) * 100).round(1) if tot_sum > 0 else 0.0
                        pie_chart = (
                            alt.Chart(pie_df).mark_arc(innerRadius=56, outerRadius=98, stroke=pie_stroke, strokeWidth=2)
                            .encode(
                                theta=alt.Theta("Marks:Q"),
                                color=alt.Color("Paper:N", scale=alt.Scale(range=pie_palette), legend=alt.Legend(orient="bottom", columns=2, labelLimit=145, title=None, labelColor=axis_title_col)),
                                tooltip=["Paper", "Marks", "Max Marks", "Share %"],
                            )
                            .properties(height=300, padding={"top": 6, "bottom": 6, "left": 6, "right": 6})
                            .configure(background="transparent").configure_view(stroke=None)
                        )
                        st.altair_chart(pie_chart, **stretch_kw(st.altair_chart))

                        # Paper Highlights Feed
                        feed_rows_html = []
                        for _, r in perf_df.iterrows():
                            ic_cls, ic_sym = ("act-icon-up", "↗") if r["Your %"] >= 75 else (("act-icon-low", "↘") if r["Marks"] < 25 else ("act-icon-mid", "→"))
                            feed_rows_html.append(
                                f'<div class="activity-row"><div style="display:flex;align-items:center;gap:8px;"><span class="{ic_cls}">{ic_sym}</span>'
                                f'<div><div style="font-size:0.81rem;font-weight:700;">{html.escape(r["Paper"])}</div>'
                                f'<div style="font-size:0.71rem;opacity:0.74;">{html.escape(r["Status"])}</div></div></div>'
                                f'<div style="font-size:0.84rem;font-weight:800;">{int(r["Marks"])}/{int(r["Max Marks"])}</div></div>'
                            )
                        st.markdown(f'<div class="bento-card"><div style="font-weight:700;font-size:0.94rem;margin-bottom:6px;">Paper Highlights</div>{"".join(feed_rows_html)}</div>', unsafe_allow_html=True)

                        # Subject Marks Dataframe (No Payment)
                        st.markdown(f"##### 📄 Semester {sem_choice} Subject Marks")
                        render_themed_dataframe(perf_df[["Paper", "Marks", "Max Marks", "Your %", "Class Avg", "Status"]].rename(columns={"Your %": "percentage"}), rename_map={"percentage": "Score %"}, subject_keys=["Marks"], max_height=290)

                        # Term Report Download Card
                        csv_stu = perf_df[["Paper", "Marks", "Max Marks", "Your %", "Class Avg", "Status"]].to_csv(index=False).encode("utf-8")
                        st.download_button("⬇️ Download Term Marksheet (CSV)", data=csv_stu, file_name=f"{stu['register_no']}_sem{sem_choice}.csv", mime="text/csv", key="stu_bento_dl", **stretch_kw(st.download_button))

                    elif stu_nav == "Analysing Tools":
                        st.markdown("#### 🔍 Interactive Academic Analysing Tools")
                        strongest, weakest = perf_df.loc[perf_df["Your %"].idxmax()], perf_df.loc[perf_df["Your %"].idxmin()]
                        gap_to_top = int(class_df["total"].max()) - int(stu["total"])
                        above_avg_count = int((perf_df["Your %"] >= perf_df["Class Avg %"]).sum())

                        st.markdown(f'<div class="policy-card" style="margin-bottom:10px;"><div class="t-class">Strongest Pillar (Sem {sem_choice})</div><div class="policy-title">{html.escape(strongest["Paper"])} ({strongest["Your %"]:.1f}%)</div><div class="policy-body">Scored <strong>{strongest["Marks"]}/{strongest["Max Marks"]}</strong>. Outperformed class average in <strong>{above_avg_count} of 6</strong> papers.</div></div>', unsafe_allow_html=True)
                        note = "Urgent mentoring advised (below 25)." if weakest["Marks"] < 25 else "Targeted revision here lifts your rank fastest."
                        st.markdown(f'<div class="policy-card" style="margin-bottom:12px;"><div class="t-class">Focus Opportunity</div><div class="policy-title">{html.escape(weakest["Paper"])} ({weakest["Your %"]:.1f}%)</div><div class="policy-body">Scored <strong>{weakest["Marks"]}/{weakest["Max Marks"]}</strong>. {note}</div></div>', unsafe_allow_html=True)

                        st.markdown("##### 🎯 Target Aggregate & What-If Grade Simulator")
                        target_pct = st.slider("Select Your Target Degree Aggregate (%)", min_value=50, max_value=95, value=75, step=1)
                        done_tot, done_max = sum(r["_tot"] for r in sem_summary_rows), sum(r["_max"] for r in sem_summary_rows)
                        done_pct = round((done_tot / done_max) * 100, 2) if done_max > 0 else 0.0
                        rem_sems = max(0, 6 - len(sem_summary_rows))
                        if rem_sems > 0:
                            future_max_total = done_max + rem_sems * 360
                            needed_per_sem_pct = round((((target_pct / 100.0) * future_max_total - done_tot) / (rem_sems * 360)) * 100, 1)
                            if needed_per_sem_pct <= 100:
                                st.success(f"Current Cumulative Aggregate: **{done_pct}%** across {len(sem_summary_rows)} semester(s). To graduate with **{target_pct}%**, aim for **{max(0.0, needed_per_sem_pct)}%** across the remaining **{rem_sems} semester(s)**.")
                            else:
                                st.warning(f"To reach **{target_pct}%** overall would require **{needed_per_sem_pct}%** in remaining semesters. Try a realistic target!")
                        else:
                            st.info(f"All 6 semesters completed! Final Cumulative Aggregate: **{done_pct}%**.")

                        st.markdown(f'<div class="policy-card" style="margin-top:10px;"><div class="t-class">Recommended Career Track</div><div class="policy-title">{html.escape(cfg["track"])}</div><div class="policy-body">Sem 3 Gap to Class Topper: <strong>{gap_to_top} marks</strong>. Leverage your strength in <strong>{html.escape(strongest["Paper"])}</strong>.</div></div>', unsafe_allow_html=True)

                    elif stu_nav == "All Semesters":
                        st.markdown("#### 📚 All Recorded Semesters Summary (With Fee Payment)")
                        render_themed_dataframe(pd.DataFrame([{k: v for k, v in r.items() if not k.startswith("_")} for r in sem_summary_rows]), rename_map={"percentage": "Aggregate %"}, max_height=340)
                        st.markdown("##### 📈 Semester-by-Semester Aggregate Trajectory")
                        sem_traj_df = pd.DataFrame([{"Semester": r["Semester"], "Aggregate %": r["percentage"]} for r in sem_summary_rows])
                        traj_chart = (
                            alt.Chart(sem_traj_df).mark_line(interpolate="monotone", point=alt.OverlayMarkDef(size=90), strokeWidth=3, color=c_primary)
                            .encode(x=alt.X("Semester:N", sort=list(sem_traj_df["Semester"]), title=None), y=alt.Y("Aggregate %:Q", scale=alt.Scale(domain=[0, 105])), tooltip=["Semester", "Aggregate %"])
                            .properties(height=260).configure(background="transparent").configure_view(stroke=None)
                            .configure_axis(labelColor=axis_lbl_col, titleColor=axis_title_col, gridColor=grid_col, domainColor=grid_col)
                        )
                        st.altair_chart(traj_chart, **stretch_kw(st.altair_chart))

                    elif stu_nav == "Edit Profile":
                        st.markdown("#### ✏️ Change My Details (Marks & Payment Locked)")
                        st.caption("Update your **Student Name**, **Email**, and **Year**. Admission No, Register No, DOB, Marks, and Payment are managed by faculty.")
                        with st.form(f"stu_self_edit_{cfg['table']}_{int(stu['id'])}"):
                            st.text_input("Admission No (Locked)", value=str(int(stu["admission_no"])), disabled=True)
                            st.text_input("Register No (Locked)", value=stu["register_no"], disabled=True)
                            st.text_input("Date of Birth (Locked)", value=stu["dob"], disabled=True)
                            new_stu_name = st.text_input("Student Name *", value=stu["student_name"])
                            new_stu_email = st.text_input("Email *", value=stu["email"])
                            yrs = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
                            new_stu_year = st.selectbox("Year *", yrs, index=yrs.index(stu["year"]) if stu["year"] in yrs else 1)

                            if st.form_submit_button("Save My Details", type="primary", **stretch_kw(st.form_submit_button)):
                                if not new_stu_name.strip() or not new_stu_email.strip():
                                    st.error("Student Name and Email cannot be empty.")
                                elif not is_valid_email(new_stu_email):
                                    st.error("Please enter a valid email address.")
                                else:
                                    ok, msg = update_student_profile_only(class_name, int(stu["id"]), new_stu_name, new_stu_year, new_stu_email)
                                    if ok:
                                        notify(msg, icon="✅")
                                        st.rerun()
                                    else:
                                        st.error(msg)
# ---------------------------------------------------------
# PAGE 3: STUDENT MANAGEMENT
# ---------------------------------------------------------
elif st.session_state.page == "Manage":
    render_stems_hero()

    with safe_container("liquid_panel"):
        if not st.session_state.admin_authenticated:
            st.markdown(
                '<div class="welcome-badge">Protected Access &bull; Faculty Only</div>'
                '<h2 style="margin:0 0 6px 0;font-size:1.7rem;">Student Management Login</h2>'
                '<p style="font-size:0.88rem;opacity:0.88;margin-bottom:1.1rem;">Enter the STEMS administration password to unlock class tables, register students, and edit marks/payment status.</p>',
                unsafe_allow_html=True,
            )
            with st.form("admin_login_form"):
                pw_col, btn_col = safe_columns([3.5, 1.1], vertical_alignment="bottom")
                with pw_col:
                    pw_input = st.text_input("Management Password", type="password", placeholder="Enter STEMS management password...")
                with btn_col:
                    unlock_btn = st.form_submit_button("Submit", type="primary", **stretch_kw(st.form_submit_button))
            if unlock_btn:
                if pw_input == ADMIN_PASSWORD:
                    st.session_state.admin_authenticated = True
                    notify("Management portal unlocked.", icon="🔓")
                    st.rerun()
                else:
                    st.error("Incorrect management password. Access denied.")
        else:
            top_l, top_r = safe_columns([3.2, 1], vertical_alignment="center")
            with top_l:
                st.markdown(f'<div class="welcome-badge">Admin Unlocked &bull; {len(CLASS_CONFIG)} Class Tables</div>', unsafe_allow_html=True)
                st.markdown("### STEMS Student Management")
            with top_r:
                if st.button("🔒 Lock Portal", key="admin_lock_btn", **stretch_kw(st.button)):
                    st.session_state.admin_authenticated = False
                    st.rerun()

            selected_class = st.selectbox("Select Class Table", list(CLASS_CONFIG.keys()))
            cfg = CLASS_CONFIG[selected_class]
            class_df = fetch_class_df(selected_class)

            tab_roster, tab_sem, tab_add, tab_add_class, tab_reset = st.tabs(["📋 Roster & Quick Edit", "📚 Semesters 1–6 & Payment", "➕ Add Student", "🏫 Add Class", "⚙️ System"])

            with tab_roster:
                if not class_df.empty:
                    with st.expander("✏️ Change Marks, DOB, Admission No, Payment & Details", expanded=True):
                        opts = {int(r["id"]): f"Adm {int(r['admission_no'])} | {r['register_no']} — {r['student_name']}" for _, r in class_df.iterrows()}
                        sel_id = st.selectbox("Select Student", options=list(opts.keys()), format_func=lambda sid: opts[sid], key=f"sel_edit_{cfg['table']}")
                        rec = class_df[class_df["id"] == sel_id].iloc[0]

                        with st.form(f"edit_form_{cfg['table']}_{sel_id}"):
                            c1, c2, c3, c4 = safe_columns([0.9, 1.2, 1.4, 1.1])
                            with c1:
                                e_adm = st.number_input("Admission No *", min_value=1, value=int(rec["admission_no"]), step=1, key=f"ea_{cfg['table']}_{sel_id}")
                            with c2:
                                e_reg = st.text_input("Register No *", value=rec["register_no"], key=f"er_{cfg['table']}_{sel_id}")
                            with c3:
                                e_name = st.text_input("Student Name *", value=rec["student_name"], key=f"en_{cfg['table']}_{sel_id}")
                            with c4:
                                e_dob = st.text_input("DOB (DD/MM/YYYY) *", value=str(rec["dob"]), key=f"edob_{cfg['table']}_{sel_id}")

                            c5, c6, c7 = safe_columns([1.6, 1.0, 1.0])
                            with c5:
                                e_email = st.text_input("Email *", value=rec["email"], key=f"ee_{cfg['table']}_{sel_id}")
                            with c6:
                                yrs = ["1st Year", "2nd Year", "3rd Year", "4th Year"]
                                e_year = st.selectbox("Year *", yrs, index=yrs.index(rec["year"]) if rec["year"] in yrs else 1, key=f"ey_{cfg['table']}_{sel_id}")
                            with c7:
                                pay_opts = ["Paid", "Unpaid"]
                                e_pay = st.selectbox("Sem 3 Payment *", pay_opts, index=pay_opts.index(rec["payment_status"]) if rec["payment_status"] in pay_opts else 0, key=f"ep_{cfg['table']}_{sel_id}")

                            st.caption("Semester 3 Subject Marks (use 'Semesters 1–6 & Payment' tab for Sem 1, 2, 4, 5, 6):")
                            em_cols = safe_columns(6)
                            e_marks = []
                            for i, (col_k, label, max_m) in enumerate(cfg["subjects"]):
                                with em_cols[i]:
                                    val = st.number_input(f"{label} (/{max_m})", min_value=0, max_value=max_m, value=min(max(int(rec[col_k]), 0), max_m), step=1, key=f"em_{cfg['table']}_{sel_id}_{col_k}")
                                    e_marks.append(int(val))

                            if st.form_submit_button("Save Changes", type="primary"):
                                if not all([e_reg.strip(), e_name.strip(), e_dob.strip(), e_email.strip()]):
                                    st.error("All profile fields are required.")
                                elif not is_valid_dob(e_dob):
                                    st.error("Please enter a valid Date of Birth in DD/MM/YYYY format.")
                                elif not is_valid_email(e_email):
                                    st.error("Please enter a valid email address.")
                                else:
                                    ok, msg = update_student_in_class(selected_class, sel_id, rec["register_no"], int(e_adm), e_reg, e_name, e_dob, e_year, e_email, e_marks, e_pay)
                                    if ok:
                                        notify(msg, icon="✅")
                                        st.rerun()
                                    else:
                                        st.error(msg)

                        del_c1, del_c2 = safe_columns([2.5, 1], vertical_alignment="center")
                        with del_c1:
                            confirm_del = st.checkbox(f"Confirm delete {rec['student_name']} ({rec['register_no']})", key=f"cdel_{cfg['table']}_{sel_id}")
                        with del_c2:
                            if st.button("🗑️ Delete Student", disabled=not confirm_del, key=f"bdel_{cfg['table']}_{sel_id}", **stretch_kw(st.button)):
                                delete_student_from_class(selected_class, sel_id, rec["register_no"])
                                notify("Student deleted.", icon="🗑️")
                                st.rerun()

                s_col, sort_col, e_col = safe_columns([2.2, 1.3, 1], vertical_alignment="bottom")
                with s_col:
                    q = st.text_input("Search Class", placeholder="Filter by Admission No, Register No, Name, DOB, or Email...").strip().lower()
                with sort_col:
                    sort_by = st.selectbox("Sort By", ["Admission No", "Register No", "Name", "Rank (Top First)"])

                filtered = class_df.copy()
                if q and not filtered.empty:
                    filtered = filtered[
                        filtered["admission_no"].astype(str).str.contains(q, na=False)
                        | filtered["register_no"].str.lower().str.contains(q, na=False)
                        | filtered["student_name"].str.lower().str.contains(q, na=False)
                        | filtered["dob"].str.lower().str.contains(q, na=False)
                        | filtered["email"].str.lower().str.contains(q, na=False)
                    ]
                if not filtered.empty:
                    if sort_by == "Name":
                        filtered = filtered.sort_values("student_name")
                    elif sort_by == "Rank (Top First)":
                        filtered = filtered.sort_values(["rank", "admission_no"])
                    elif sort_by == "Register No":
                        filtered = filtered.sort_values("register_no")
                    else:
                        filtered = filtered.sort_values("admission_no")

                with e_col:
                    csv_bytes = filtered.drop(columns=["id"]).to_csv(index=False).encode("utf-8") if not filtered.empty else b" "
                    st.download_button("⬇️ Export CSV", data=csv_bytes, file_name=f"{cfg['table']}.csv", mime="text/csv", key="admin_export_btn", disabled=filtered.empty, **stretch_kw(st.download_button))

                if filtered.empty:
                    st.info("No matching students in this table.")
                else:
                    rename_map = {"admission_no": "Adm No", "register_no": "Register No", "student_name": "Student Name", "dob": "DOB", "course": "Course", "year": "Year", "email": "Email", "total": "Total", "percentage": "Score %", "rank": "Rank", "payment_status": "Payment"}
                    subj_keys = []
                    for col_k, label, _ in cfg["subjects"]:
                        rename_map[col_k] = label
                        subj_keys.append(col_k)
                    view_df = filtered.drop(columns=["id"])
                    st.caption(f"Showing **{len(view_df)}** students in **{selected_class}**")
                    render_themed_dataframe(view_df, rename_map=rename_map, subject_keys=subj_keys, max_height=460)

            with tab_sem:
                if class_df.empty:
                    st.info("No students in this class.")
                else:
                    sem_stu_opts = {row["register_no"]: f"Adm {int(row['admission_no'])} | {row['register_no']} — {row['student_name']}" for _, row in class_df.iterrows()}
                    s1, s2 = safe_columns([2, 1])
                    with s1:
                        target_reg = st.selectbox("Select Student", options=list(sem_stu_opts.keys()), format_func=lambda rg: sem_stu_opts[rg], key=f"sem_stu_{cfg['table']}")
                    with s2:
                        target_sem = st.selectbox("Select Semester (1–6)", [1, 2, 3, 4, 5, 6], index=3, format_func=lambda s: f"Semester {s}", key=f"sem_num_{cfg['table']}")

                    existing_sems = fetch_student_semesters(selected_class, target_reg)
                    if target_sem in existing_sems:
                        cur_data = existing_sems[target_sem]
                        default_period, default_papers, default_pay = cur_data["exam_period"], cur_data["papers"], cur_data["payment_status"]
                        st.info(f"Editing existing **Semester {target_sem}** record for `{target_reg}`.")
                    else:
                        default_period = SEM_DATES[target_sem]
                        default_papers = [("Major I", 0, 70), ("Major II", 0, 70), ("Minor I", 0, 70), ("Minor II", 0, 70), ("MDC", 0, 50), ("VAC / AEC", 0, 50)]
                        default_pay = "Unpaid"
                        st.caption(f"Inserting new **Semester {target_sem}** record for `{target_reg}`.")

                    with st.form(f"sem_form_{cfg['table']}_{target_reg}_{target_sem}"):
                        sp1, sp2 = safe_columns([2, 1])
                        with sp1:
                            f_period = st.text_input("Exam Period / Date Range", value=default_period)
                        with sp2:
                            f_pay = st.selectbox("Payment Status *", ["Paid", "Unpaid"], index=0 if default_pay == "Paid" else 1)

                        st.markdown("##### 6 Papers (Name, Marks Obtained, Max Marks)")
                        edited_papers = []
                        for i in range(6):
                            pn_def, pm_def, px_def = default_papers[i]
                            pc1, pc2, pc3 = safe_columns([2, 1, 1])
                            with pc1:
                                pn = st.text_input(f"Paper {i+1} Name", value=pn_def, key=f"pn_{target_reg}_{target_sem}_{i}")
                            with pc2:
                                pm = st.number_input("Marks", min_value=0, max_value=200, value=int(pm_def), step=1, key=f"pm_{target_reg}_{target_sem}_{i}")
                            with pc3:
                                px = st.number_input("Max", min_value=1, max_value=200, value=int(px_def), step=1, key=f"px_{target_reg}_{target_sem}_{i}")
                            edited_papers.append((pn, int(pm), int(px)))

                        if st.form_submit_button(f"Save Semester {target_sem} Record", type="primary"):
                            upsert_semester_record(selected_class, target_reg, target_sem, f_period, edited_papers, f_pay)
                            notify(f"Saved Semester {target_sem} marks & payment status for {target_reg}.", icon="✅")
                            st.rerun()

            with tab_add:
                next_adm = get_next_admission_no()
                with st.form(f"add_form_{cfg['table']}"):
                    c1, c2 = safe_columns(2)
                    with c1:
                        new_adm = st.number_input("Admission No *", min_value=1, value=next_adm, step=1)
                        new_reg = st.text_input("Register No *", placeholder=f"e.g., {cfg['prefix']}041")
                        new_name = st.text_input("Student Name *")
                        new_dob = st.text_input("Date of Birth (DD/MM/YYYY) *", value="15/06/2007")
                    with c2:
                        new_email = st.text_input("Email *", placeholder="student@gmail.com")
                        new_year = st.selectbox("Year *", ["1st Year", "2nd Year", "3rd Year", "4th Year"], index=1)
                        new_pay = st.selectbox("Payment Status *", ["Paid", "Unpaid"], index=0)

                    st.markdown("##### Semester 3 Subject Marks")
                    m_cols = safe_columns(3)
                    new_marks = []
                    for i, (_, label, max_m) in enumerate(cfg["subjects"]):
                        with m_cols[i % 3]:
                            val = st.number_input(f"{label} (Max {max_m})", min_value=0, max_value=max_m, value=min(40, max_m), step=1, key=f"add_{cfg['table']}_{i}")
                            new_marks.append(int(val))

                    if st.form_submit_button("Add Student", type="primary"):
                        if not all([new_reg.strip(), new_name.strip(), new_dob.strip(), new_email.strip()]):
                            st.error("Admission No, Register No, Student Name, DOB, and Email are required.")
                        elif not is_valid_dob(new_dob):
                            st.error("Please enter Date of Birth in DD/MM/YYYY format.")
                        elif not is_valid_email(new_email):
                            st.error("Please enter a valid email address.")
                        else:
                            ok, msg = add_student_to_class(selected_class, int(new_adm), new_reg, new_name, new_dob, new_year, new_email, new_marks, new_pay)
                            if ok:
                                st.success(msg)
                                notify(msg, icon="✅")
                            else:
                                st.error(msg)

            with tab_add_class:
                st.markdown("### Create a new class / department")
                st.caption("Add departments such as B.Tech, B.Arch, or other courses. Each class receives its own database table.")
                with st.form("create_class_form"):
                    class_name_new = st.text_input("Class name *", placeholder="e.g. B.Tech")
                    prefix_new = st.text_input("Register number prefix *", placeholder="e.g. MO26BTCR")
                    year_new = st.selectbox("Default year", ["1st Year", "2nd Year", "3rd Year", "4th Year"])
                    track_new = st.text_input("Department / career track", placeholder="e.g. Engineering and Technology")
                    st.markdown("#### Six subjects")
                    subject_defs_new = []
                    subject_cols_new = safe_columns(2)
                    for idx in range(6):
                        with subject_cols_new[idx % 2]:
                            subject_label = st.text_input(f"Subject {idx + 1} name *", value=f"Subject {idx + 1}", key=f"new_cls_sub_{idx}")
                            subject_max = st.number_input(f"Subject {idx + 1} maximum marks", min_value=1, max_value=200, value=100, key=f"new_cls_max_{idx}")
                        subject_key = re.sub(r"[^a-z0-9]+", "_", subject_label.lower()).strip("_")
                        subject_defs_new.append((subject_key or f"subject_{idx+1}", subject_label.strip(), int(subject_max)))
                    if st.form_submit_button("Create Class Table", type="primary"):
                        clean_name = class_name_new.strip()
                        table_name = re.sub(r"[^a-z0-9]+", "_", clean_name.lower()).strip("_")
                        clean_prefix = re.sub(r"[^A-Za-z0-9]", "", prefix_new).upper()
                        if not clean_name or not clean_prefix or not all(x[1] for x in subject_defs_new):
                            st.error("Enter a class name, register prefix, and all six subject names.")
                        elif clean_name in CLASS_CONFIG:
                            st.error("This class already exists.")
                        elif not table_name or table_name in {v["table"] for v in CLASS_CONFIG.values()}:
                            st.error("This class would create a duplicate or invalid table name.")
                        elif len({x[0] for x in subject_defs_new}) != 6:
                            st.error("Subject names must be unique so each database column has a different name.")
                        else:
                            new_cfg = {
                                "table": table_name,
                                "prefix": clean_prefix,
                                "year": year_new,
                                "subjects": subject_defs_new,
                                "track": track_new.strip() or clean_name,
                            }
                            try:
                                save_custom_class(clean_name, new_cfg)
                                notify(f"{clean_name} class table created successfully.", icon="🏫")
                                st.rerun()
                            except sqlite3.IntegrityError:
                                st.error("A class with this name already exists in the saved class list.")

            with tab_reset:
                st.caption(f"Reset restores all {len(CLASS_CONFIG)} class tables (Admission Nos starting at 5000 and BCA/Kerala DOBs) plus Semesters 1–3 records.")
                b1, b2, b3 = safe_columns(3)
                with b1:
                    if st.button("Reset All Class Tables & Semesters", key="reset_all_btn", **stretch_kw(st.button)):
                        reset_all_databases()
                        st.session_state.student_reg_no = ""
                        st.session_state.student_dob = ""
                        st.session_state.stu_reg_input = ""
                        st.session_state.stu_dob_input = ""
                        notify("All class tables and semester records restored.", icon="🔄")
                        st.rerun()


# ---------------------------------------------------------

elif st.session_state.page == "QR Attendance":
    page_header("CAMPUS OPERATIONS", "QR Attendance", "Create attendance sessions and maintain a searchable daily register.", "▦")
    if require_admin_access():
        students = get_all_students_for_tools()
        c1, c2, c3 = st.columns(3)
        with c1: st.metric("Students", len(students))
        with c2:
            with get_connection() as conn: today_count = conn.execute("SELECT COUNT(*) FROM attendance_records WHERE attendance_date=?", (datetime.now().strftime('%Y-%m-%d'),)).fetchone()[0]
            st.metric("Today's records", today_count)
        with c3:
            with get_connection() as conn: present_count = conn.execute("SELECT COUNT(*) FROM attendance_records WHERE attendance_date=? AND status='Present'", (datetime.now().strftime('%Y-%m-%d'),)).fetchone()[0]
            st.metric("Present today", present_count)
        st.markdown("### Create an attendance session")
        with st.form("qr_attendance_form"):
            a,b,c = st.columns([1.2,1,1])
            with a: cls = st.selectbox("Class", list(CLASS_CONFIG.keys()), key="qr_cls")
            with b: att_date = st.date_input("Date", value=datetime.now().date(), key="qr_date")
            with c: session_code = st.text_input("Session code", value=f"STEMS-{datetime.now():%y%m%d}")
            student_options = students[students["class_name"] == cls] if not students.empty else pd.DataFrame()
            reg = st.selectbox("Student", student_options["register_no"].tolist() if not student_options.empty else ["No students"])
            status = st.radio("Attendance", ["Present", "Absent"], horizontal=True)
            save_att = st.form_submit_button("Save Attendance", type="primary")
        qr_payload = f"STEMS|{cls}|{att_date.isoformat()}|{session_code.strip()}"
        try:
            import qrcode
            qr_img = qrcode.make(qr_payload)
            qr_buffer = io.BytesIO()
            qr_img.save(qr_buffer, format="PNG")
            st.image(qr_buffer.getvalue(), caption="Attendance session QR code", width=190)
        except ImportError:
            st.info("To display scannable QR codes, install the optional package: pip install qrcode[pil]")
            st.code(qr_payload)
        if save_att and not student_options.empty:
            with get_connection() as conn:
                conn.execute("INSERT INTO attendance_records(class_name,register_no,attendance_date,status,session_code) VALUES(?,?,?,?,?)", (cls,reg,att_date.isoformat(),status,session_code.strip()))
                conn.commit()
            notify("Attendance record saved.")
        with get_connection() as conn: att_df = pd.read_sql_query("SELECT class_name,register_no,attendance_date,status,session_code FROM attendance_records ORDER BY attendance_date DESC,id DESC", conn)
        st.markdown("### Attendance register")
        if not att_df.empty: render_themed_dataframe(att_df, max_height=340)
        else: st.info("No attendance records yet. Create the first session above.")
        st.caption("A QR session code is recorded for audit. Camera-based QR scanning can be connected as a later enhancement.")

elif st.session_state.page == "Transport Management":
    page_header("CAMPUS OPERATIONS", "Transport Management", "Manage bus routes, drivers and service availability.", "↗")
    if require_admin_access():
        with get_connection() as conn: routes = pd.read_sql_query("SELECT * FROM transport_routes ORDER BY route_name", conn)
        m1,m2,m3 = st.columns(3)
        m1.metric("Routes", len(routes)); m2.metric("Active buses", int(routes["active"].sum()) if not routes.empty else 0); m3.metric("Inactive", int((routes["active"]==0).sum()) if not routes.empty else 0)
        with st.expander("＋ Add a bus route", expanded=routes.empty):
            with st.form("transport_add"):
                x1,x2 = st.columns(2)
                rn=x1.text_input("Route name"); bus=x2.text_input("Bus number")
                x3,x4=x2.columns(2) if False else (None,None)
                driver=st.text_input("Driver name"); phone=st.text_input("Driver phone"); details=st.text_area("Route / stops")
                active=st.checkbox("Currently active", value=True)
                if st.form_submit_button("Save route", type="primary"):
                    if rn.strip() and bus.strip() and driver.strip():
                        with get_connection() as conn: conn.execute("INSERT INTO transport_routes(route_name,bus_number,driver_name,driver_phone,route_details,active) VALUES(?,?,?,?,?,?)",(rn,bus,driver,phone,details,int(active))); conn.commit()
                        notify("Transport route added."); st.rerun()
                    else: st.error("Route name, bus number and driver are required.")
        if not routes.empty:
            render_themed_dataframe(routes.drop(columns=["id"]), rename_map={"route_name":"Route","bus_number":"Bus","driver_name":"Driver","driver_phone":"Phone","route_details":"Stops","active":"Active"})
            route_id=st.selectbox("Update route availability", routes["id"].tolist(), format_func=lambda i: f"{routes.loc[routes.id==i,'route_name'].iloc[0]} — {routes.loc[routes.id==i,'bus_number'].iloc[0]}")
            new_active=st.selectbox("Status",["Active","Inactive"])
            if st.button("Update bus status", type="primary"):
                with get_connection() as conn: conn.execute("UPDATE transport_routes SET active=? WHERE id=?",(int(new_active=="Active"),route_id)); conn.commit()
                st.rerun()

elif st.session_state.page == "Library Management":
    page_header("CAMPUS RESOURCES", "Library Management", "Catalogue books, monitor availability and record book issues.", "▤")
    if require_admin_access():
        with get_connection() as conn: books=pd.read_sql_query("SELECT * FROM library_books ORDER BY title",conn); loans=pd.read_sql_query("SELECT * FROM library_loans WHERE returned=0 ORDER BY due_date",conn)
        x1,x2,x3=st.columns(3); x1.metric("Book titles",len(books)); x2.metric("Available copies",int(books.copies_available.sum()) if not books.empty else 0); x3.metric("Open loans",len(loans))
        with st.expander("＋ Add a book"):
            with st.form("library_add"):
                title=st.text_input("Book title"); author=st.text_input("Author"); isbn=st.text_input("ISBN"); copies=st.number_input("Total copies",1,500,1)
                if st.form_submit_button("Add to catalogue",type="primary"):
                    if title.strip():
                        with get_connection() as conn: conn.execute("INSERT INTO library_books(title,author,isbn,copies_total,copies_available) VALUES(?,?,?,?,?)",(title,author,isbn,int(copies),int(copies))); conn.commit()
                        notify("Book added."); st.rerun()
                    else: st.error("Enter a book title.")
        if not books.empty:
            render_themed_dataframe(books.drop(columns=["id"]),rename_map={"title":"Title","author":"Author","isbn":"ISBN","copies_total":"Total","copies_available":"Available"})
            st.markdown("### Issue a book")
            with st.form("library_issue"):
                book_id=st.selectbox("Book",books.id.tolist(),format_func=lambda i: books.loc[books.id==i,"title"].iloc[0]); reg=st.text_input("Student register number"); due=st.date_input("Due date")
                if st.form_submit_button("Issue book",type="primary"):
                    avail=int(books.loc[books.id==book_id,"copies_available"].iloc[0])
                    if not reg.strip(): st.error("Enter a register number.")
                    elif avail<1: st.error("No copies available.")
                    else:
                        with get_connection() as conn: conn.execute("INSERT INTO library_loans(register_no,book_id,issue_date,due_date) VALUES(?,?,?,?)",(reg,book_id,datetime.now().date().isoformat(),due.isoformat())); conn.execute("UPDATE library_books SET copies_available=copies_available-1 WHERE id=?",(book_id,)); conn.commit()
                        notify("Book issued."); st.rerun()
        if not loans.empty:
            st.markdown("### Outstanding loans")
            render_themed_dataframe(loans.drop(columns=["id"]),max_height=220)
            loan_id=st.selectbox("Loan to return",loans.id.tolist(),format_func=lambda i: f"{loans.loc[loans.id==i,'register_no'].iloc[0]} — loan #{i}")
            if st.button("Mark as returned"):
                with get_connection() as conn:
                    book_id=conn.execute("SELECT book_id FROM library_loans WHERE id=?",(loan_id,)).fetchone()[0]
                    conn.execute("UPDATE library_loans SET returned=1 WHERE id=?",(loan_id,)); conn.execute("UPDATE library_books SET copies_available=copies_available+1 WHERE id=?",(book_id,)); conn.commit()
                st.rerun()

elif st.session_state.page == "Inventory Management":
    page_header("CAMPUS RESOURCES", "Inventory Management", "Track classroom, office and laboratory assets in one place.", "▣")
    if require_admin_access():
        with get_connection() as conn: inv=pd.read_sql_query("SELECT * FROM inventory_assets ORDER BY category,asset_name",conn)
        a,b,c=st.columns(3); a.metric("Asset types",len(inv)); b.metric("Total units",int(inv.quantity.sum()) if not inv.empty else 0); c.metric("Needs attention",int((inv.condition_status!='Good').sum()) if not inv.empty else 0)
        with st.form("inventory_add"):
            st.markdown("### Register an asset")
            q1,q2=st.columns(2); name=q1.text_input("Asset name"); category=q2.selectbox("Category",["Laboratory","Classroom","IT Equipment","Furniture","Sports","Other"])
            q3,q4,q5=st.columns(3); qty=q3.number_input("Quantity",1,10000,1); loc=q4.text_input("Location"); condition=q5.selectbox("Condition",["Good","Needs repair","Unserviceable"])
            if st.form_submit_button("Add asset",type="primary"):
                if name.strip():
                    with get_connection() as conn: conn.execute("INSERT INTO inventory_assets(asset_name,category,quantity,location,condition_status) VALUES(?,?,?,?,?)",(name,category,int(qty),loc,condition)); conn.commit()
                    notify("Asset registered."); st.rerun()
                else: st.error("Enter an asset name.")
        if not inv.empty: render_themed_dataframe(inv.drop(columns=["id"]),rename_map={"asset_name":"Asset","category":"Category","quantity":"Qty","location":"Location","condition_status":"Condition"})

elif st.session_state.page == "Timetable & Conflicts":
    page_header("ACADEMIC PLANNING", "Timetable & Conflicts", "Build class schedules and automatically flag overlapping sessions.", "▦")
    if require_admin_access():
        with get_connection() as conn: tt=pd.read_sql_query("SELECT * FROM timetable_entries ORDER BY weekday,start_time",conn)
        with st.form("timetable_add"):
            st.markdown("### Add a timetable slot")
            c1,c2=st.columns(2); cls=c1.selectbox("Class",list(CLASS_CONFIG.keys())); day=c2.selectbox("Day",["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"])
            c3,c4,c5=st.columns(3); start=c3.time_input("Start"); end=c4.time_input("End"); room=c5.text_input("Room")
            subject=st.text_input("Subject"); teacher=st.text_input("Teacher")
            if st.form_submit_button("Check and save slot",type="primary"):
                if end<=start: st.error("End time must be after start time.")
                elif not subject.strip() or not teacher.strip() or not room.strip(): st.error("Subject, teacher and room are required.")
                else:
                    with get_connection() as conn:
                        conflicts=conn.execute("SELECT * FROM timetable_entries WHERE weekday=? AND ((class_name=? AND start_time<? AND end_time>?) OR (teacher=? AND start_time<? AND end_time>?) OR (room=? AND start_time<? AND end_time>?))",(day,cls,end.strftime('%H:%M'),start.strftime('%H:%M'),teacher,end.strftime('%H:%M'),start.strftime('%H:%M'),room,end.strftime('%H:%M'),start.strftime('%H:%M'))).fetchall()
                        if conflicts: st.error("Conflict detected: this class, teacher or room already has a session in that time range.")
                        else:
                            conn.execute("INSERT INTO timetable_entries(class_name,weekday,start_time,end_time,subject,teacher,room) VALUES(?,?,?,?,?,?,?)",(cls,day,start.strftime('%H:%M'),end.strftime('%H:%M'),subject,teacher,room)); conn.commit(); notify("Timetable slot saved."); st.rerun()
        if not tt.empty: render_themed_dataframe(tt.drop(columns=["id"]),max_height=360)
        else: st.info("No timetable slots added yet.")

elif st.session_state.page == "Reports & Exports":
    page_header("INSIGHTS & EXPORTS", "Reports & Exports", "Download class rosters and consolidated academic summaries.", "▥")
    if require_admin_access():
        cls=st.selectbox("Choose class",list(CLASS_CONFIG.keys()),key="report_class"); df=fetch_class_df(cls)
        a,b,c=st.columns(3); a.metric("Students",len(df)); b.metric("Class average",f"{df.percentage.mean():.1f}%" if not df.empty else "—"); c.metric("Fee pending",int((df.payment_status=='Unpaid').sum()) if not df.empty else 0)
        if not df.empty:
            st.markdown("### Academic overview")
            st.bar_chart(df[["student_name","percentage"]].set_index("student_name"),height=280)
            report_df = df.drop(columns=["id"])
            excel_buffer = io.BytesIO()
            with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
                report_df.to_excel(writer, index=False, sheet_name="Class Report")
            st.download_button("Download class report (CSV)",report_df.to_csv(index=False).encode(),file_name=f"{CLASS_CONFIG[cls]['table']}_report.csv",mime="text/csv",type="primary")
            st.download_button("Download class report (Excel)",excel_buffer.getvalue(),file_name=f"{CLASS_CONFIG[cls]['table']}_report.xlsx",mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

elif st.session_state.page == "Alumni Management":
    page_header("COMMUNITY NETWORK", "Alumni Management", "Keep a searchable record of graduates and their career journeys.", "◎")
    if require_admin_access():
        with get_connection() as conn: alumni=pd.read_sql_query("SELECT * FROM alumni_records ORDER BY graduation_year DESC,full_name",conn)
        with st.form("alumni_add"):
            st.markdown("### Add an alumnus")
            nm=st.text_input("Full name"); reg=st.text_input("Register number"); yr=st.number_input("Graduation year",min_value=1990,max_value=2100,value=datetime.now().year); course=st.selectbox("Course",list(CLASS_CONFIG.keys())); email=st.text_input("Email"); role=st.text_input("Current role"); org=st.text_input("Organization")
            if st.form_submit_button("Save alumni profile",type="primary"):
                if nm.strip():
                    with get_connection() as conn: conn.execute("INSERT INTO alumni_records(full_name,register_no,graduation_year,course,email,current_role,organization) VALUES(?,?,?,?,?,?,?)",(nm,reg,int(yr),course,email,role,org)); conn.commit()
                    notify("Alumni profile saved."); st.rerun()
                else: st.error("Full name is required.")
        search=st.text_input("Search alumni by name, course or organization")
        if search and not alumni.empty: alumni=alumni[alumni.astype(str).apply(lambda col: col.str.contains(search,case=False,na=False)).any(axis=1)]
        if not alumni.empty: render_themed_dataframe(alumni.drop(columns=["id"]),max_height=350)
        else: st.info("No alumni profiles found yet.")

elif st.session_state.page == "Academic Risk Alerts":
    page_header("STUDENT SUCCESS", "Academic Risk Alerts", "Identify students who may need early academic support and mentoring.", "⚑")
    if require_admin_access():
        cls=st.selectbox("Class",list(CLASS_CONFIG.keys()),key="risk_class"); df=fetch_class_df(cls)
        if not df.empty:
            subject_cols=[c[0] for c in CLASS_CONFIG[cls]["subjects"]]
            df=df.copy(); df["risk_subjects"]=df.apply(lambda r:[c for c in subject_cols if int(r[c]) < (CLASS_CONFIG[cls]["subjects"][subject_cols.index(c)][2]*0.40)] ,axis=1)
            df["risk_level"]=df.apply(lambda r:"High" if any(int(r[c]) < 25 for c in r["risk_subjects"]) else ("Medium" if r["risk_subjects"] else "Low"),axis=1)
            high=int((df.risk_level=="High").sum()); medium=int((df.risk_level=="Medium").sum()); low=int((df.risk_level=="Low").sum())
            a,b,c=st.columns(3); a.metric("High risk",high); b.metric("Needs attention",medium); c.metric("On track",low)
            risk_df=df[df.risk_level!="Low"].copy(); risk_df["Subjects to review"]=risk_df.risk_subjects.apply(lambda xs:", ".join(xs)); risk_df=risk_df[["register_no","student_name","percentage","risk_level","Subjects to review"]].rename(columns={"register_no":"Register No","student_name":"Student","percentage":"Percentage","risk_level":"Risk level"})
            if risk_df.empty: st.success("No students currently meet the risk-alert criteria.")
            else: render_themed_dataframe(risk_df,rename_map={"Percentage":"Percentage"},max_height=400)
            st.caption("Risk is a screening indicator based on low subject marks, not a final academic decision. Faculty should review the student's full context before taking action.")
        else: st.info("No student records available for this class.")