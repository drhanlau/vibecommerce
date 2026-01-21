import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

SPREADSHEET_ID = "1cZoTYyeJG-qGYhNJmpXe27hs5D-6ca9S7sodJfQkJTc"
CREDENTIALS_FILE = "credentials.json"


def get_client():
    """Authenticate and return a gspread client."""
    creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=SCOPES)
    return gspread.authorize(creds)


def get_spreadsheet():
    """Get the spreadsheet by ID."""
    client = get_client()
    return client.open_by_key(SPREADSHEET_ID)


def main():
    spreadsheet = get_spreadsheet()
    print(f"Connected to: {spreadsheet.title}")

    # Get the first worksheet
    worksheet = spreadsheet.sheet1
    print(f"Worksheet: {worksheet.title}")

    # Read all data
    data = worksheet.get_all_records()
    print(f"Found {len(data)} rows of data")

    for row in data:
        print(row)


if __name__ == "__main__":
    main()
