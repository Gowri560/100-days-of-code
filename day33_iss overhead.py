import requests
from datetime import datetime
import smtplib
import time

# ---------------- YOUR CONFIG ---------------- #
MY_LAT = 12.9716   # Your latitude (example: Bangalore)
MY_LONG = 77.5946  # Your longitude
MY_EMAIL = "your_email@gmail.com"
MY_PASSWORD = "your_app_password"   # Use Gmail App Password if Gmail
TO_EMAIL = "receiver_email@gmail.com"


# ---------------- CHECK ISS POSITION ---------------- #
def is_iss_overhead():
    response = requests.get("http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    # Check if ISS is within +5 or -5 degrees of your position
    if (MY_LAT - 5 <= iss_latitude <= MY_LAT + 5) and (MY_LONG - 5 <= iss_longitude <= MY_LONG + 5):
        return True


# ---------------- CHECK IF IT'S NIGHT ---------------- #
def is_night():
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }
    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()

    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.utcnow().hour

    if time_now >= sunset or time_now <= sunrise:
        return True


# ---------------- MAIN LOOP ---------------- #
while True:
    time.sleep(60)  # Run every 60 seconds
    if is_iss_overhead() and is_night():
        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as connection:
                connection.starttls()
                connection.login(MY_EMAIL, MY_PASSWORD)
                connection.sendmail(
                    from_addr=MY_EMAIL,
                    to_addrs=TO_EMAIL,
                    msg="Subject:Look Up!\n\nThe ISS is above you in the sky!"
                )
            print("✅ Email sent! The ISS is above you.")
        except Exception as e:
            print("❌ Email failed:", e)
