import gspread
from google.oauth2.service_account import Credentials
from typing import Optional, List, Dict
from dotenv import load_dotenv
import os

load_dotenv()

SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]

def get_sheet(sheet_name: str = "Sheet1"):
    creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
    client = gspread.authorize(creds)
    spreadsheet = client.open_by_key(os.environ["SHEET_ID"])
    return spreadsheet.worksheet(sheet_name)

def get_all_records() -> List[Dict]:
    """Return all rows as a list of dicts keyed by header names."""
    return get_sheet().get_all_records()

def find_by_field(field: str, value: str) -> Optional[Dict]:
    """Find the first row where `field` matches `value`."""
    records = get_all_records()
    for row in records:
        if str(row.get(field, "")).lower() == value.lower():
            return row
    return None