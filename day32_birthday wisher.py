import smtplib
import datetime as dt
import pandas as pd
import random

# ---------------- CONFIG ---------------- #
MY_EMAIL = "your_email@gmail.com"          # <-- replace with your Gmail
MY_PASSWORD = "your_app_password"          # <-- replace with 16-char App Password

# ---------------- GET TODAY'S DATE ---------------- #
today = (dt.datetime.now().month, dt.datetime.now().day)

# ---------------- READ BIRTHDAY DATA ---------------- #
data = pd.read_csv("birthdays.csv")
birthdays_dict = {(row.month, row.day): row for (index, row) in data.iterrows()}

# ---------------- CHECK IF TODAY MATCHES ---------------- #
if today in birthdays_dict:
    birthday_person = birthdays_dict[today]

    # Pick a random letter template (files must be in project folder)
    file_path = f"letter_{random.randint(1,3)}.txt"
    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace("[NAME]", birthday_person["name"])

    # ---------------- SEND EMAIL ---------------- #
    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(MY_EMAIL, MY_PASSWORD)
            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs=birthday_person["gowrilakshmiprayaga@gmail.com"],
                msg=f"Subject:Happy Birthday!\n\n{contents}"
            )
        print("✅ Email sent successfully!")
    except Exception as e:
        print("❌ Failed to send email:", e)
