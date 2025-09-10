import gspread
from oauth2client.service_account import ServiceAccountCredentials

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name(r"D:\yuvashakti-app\service_account.json", scope)
client = gspread.authorize(creds)

# replace with either the sheet name or the sheet ID
sh = client.open("Yuva Kendra")            # open by name
# or: sh = client.open_by_key("SHEET_ID")        # open by ID

ws = sh.sheet1
print(ws.row_count, "rows available")
print(ws.get_all_records()[:3])  # prints first 3 records (if any)
