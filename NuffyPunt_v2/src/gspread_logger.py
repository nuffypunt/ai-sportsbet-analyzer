# Optional Google Sheets logger. Disabled by default. To enable:
# 1) Create a Google Service Account and download JSON creds.
# 2) Share the target Google Sheet with the service account email.
# 3) Set ENABLE_GSHEET=True and GSPREAD_CREDS_FILE=path/to/creds.json in .env.

import os
import csv
from datetime import datetime
from .config import ENABLE_GSHEET, GSPREAD_CREDS_file, LOG_CSV

if ENABLE_GSHEET:
    import gspread
    from google.oauth2.service_account import Credentials

def log_to_csv(alert):
    os.makedirs(os.path.dirname(LOG_CSV), exist_ok=True)
    exists = os.path.exists(LOG_CSV)
    with open(LOG_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(["timestamp","sport","teams","bookmaker","pick","odds","edge"])
        writer.writerow([
            datetime.utcnow().isoformat(),
            alert.get("sport"),
            " vs ".join(alert.get("teams", [])),
            alert.get("bookmaker"),
            alert.get("pick"),
            alert.get("odds"),
            f"{alert.get('edge'):.4f}"
        ])

def log_to_gsheet(alert):
    if not ENABLE_GSHEET:
        return
    creds_path = GSPREAD_CREDS_file
    if not os.path.exists(creds_path):
        print(f"[gspread_logger] GSpread creds file not found: {creds_path}")
        return
    sc = Credentials.from_service_account_file(creds_path, scopes=["https://www.googleapis.com/auth/spreadsheets"])
    gc = gspread.authorize(sc)
    # Update this with your sheet name/ID
    sheet_key = os.getenv("GSPREAD_SHEET_KEY", "")
    if not sheet_key:
        print("[gspread_logger] GSPREAD_SHEET_KEY not set.")
        return
    sh = gc.open_by_key(sheet_key)
    worksheet = sh.sheet1
    worksheet.append_row([
        datetime.utcnow().isoformat(),
        alert.get('sport'),
        " vs ".join(alert.get('teams', [])),
        alert.get('bookmaker'),
        alert.get('pick'),
        alert.get('odds'),
        f"{alert.get('edge'):.4f}"
    ])

def log_alert(alert):
    try:
        log_to_csv(alert)
        if ENABLE_GSHEET:
            log_to_gsheet(alert)
    except Exception as e:
        print(f"[gspread_logger] Error logging: {e}")
