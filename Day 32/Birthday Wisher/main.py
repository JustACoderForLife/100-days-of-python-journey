##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.

import pandas as pd
import smtplib
import datetime as dt
import random

df = pd.read_csv("birthdays.csv")
my_email = "pythontesting71@gmail.com"
password = "vozs fxry kkuh oggh"

now = dt.datetime.now()
if df.loc[df["name"] == "Vivaan", "month"].item():
    leter_no = random.randint(1, 3)
    with open(
        f"D:/Installed Applications/Python(User - Vivaan)/Python Projects/100 days of code - Angela Yu/100 Days of Code (Days 15 to 100)/Day 32/Birthday Wisher/letter_templates/letter_{leter_no}.txt"
    ) as letter:
        content = letter.read()
        send_this = content.replace("[NAME]", "Dhwani")
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs="dhwanigupta@gmail.com",
                msg=f"Subject:Happy Birthday!\n\n{send_this}",
            )
else:
    print("Didn't work")
