from google.oauth2 import service_account
from googleapiclient.discovery import build

SPREADSHEET_ID = "BszkZkY9KsL4XWBCWd52Y7i4Gz-wobleOTvkeFQz0"  # نفس ID ديالك
SHEET_NAME = "leads"

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

creds = service_account.Credentials.from_service_account_file(
    "telegram-leads-bot-483217-97852950c39a.json",
    scopes=SCOPES
)

service = build("sheets", "v4", credentials=creds)

values = [[
    "reddit",
    "test title",
    "test description",
    "unknown"
]]

body = {"values": values}

service.spreadsheets().values().append(
    spreadsheetId=SPREADSHEET_ID,
    range=SHEET_NAME,
    valueInputOption="RAW",
    insertDataOption="INSERT_ROWS",
    body=body
).execute()

print("✅ Row added to Google Sheet")
