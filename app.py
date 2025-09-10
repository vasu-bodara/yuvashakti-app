from flask import Flask, render_template, request, redirect
import gspread
from oauth2client.service_account import ServiceAccountCredentials

app = Flask(__name__)

# ===== Google Sheets Setup =====
scope = ["https://spreadsheets.google.com/feeds",
         "https://www.googleapis.com/auth/drive"]

import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
cred_path = os.path.join(BASE_DIR, "GSPREAD_CREDS")

creds = ServiceAccountCredentials.from_json_keyfile_name(cred_path, scope)
client = gspread.authorize(creds)

# Open the Google Sheet (replace with your sheet name)
sh = client.open("Yuva Kendra")   # whole Google Sheet file

# ===== Routes =====

@app.route("/")
def home():
    return redirect("/add")


@app.route("/add")
def add():
    # Get worksheet (tab) names for dropdown
    yuva_kendras = [ws.title for ws in sh.worksheets()]
    return render_template("add.html", yuva_kendras=yuva_kendras)


@app.route("/submit", methods=["POST"])
def submit():
    date = request.form.get("date")
    pushp_no = request.form.get("pushp_no")
    yuva_kendra = request.form.get("yuva_kendra")  
    bhav_feri = request.form.get("bhav_feri")
    yuvan = request.form.get("yuvan")
    taken_by = request.form.get("taken_by")
    video_count = request.form.get("video_count")

    # Open that worksheet
    worksheet = sh.worksheet(yuva_kendra)

    # Append row
    worksheet.append_row([date, pushp_no, yuva_kendra, bhav_feri, yuvan, taken_by, video_count])

    return redirect("/view")


@app.route("/view")
def view():
    sheet_id = "15CQTdCjxkwAEjlqx-OxBSbJE4U6Bok_vfoO5wHcudBw"
    sheet_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit"
    return redirect(sheet_url)


if __name__ == "__main__":
    app.run(debug=True)
