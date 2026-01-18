import smtplib
import pandas as pd
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

EMAIL_ADDRESS = "gsjosjoa27.7@gmail.com"
APP_PASSWORD = "xfxe zzyn ovzg anih"

# Load Excel file
df = pd.read_excel("emails.xlsx")

# SMTP setup
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(EMAIL_ADDRESS, APP_PASSWORD)
for index, row in df.iterrows():
    receiver_email = row["email"]
    name = row["name"]
    message_text = row["message"]

    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = receiver_email
    msg["Subject"] = "Automated Email Test"

    body = f"""Hello {name},

{message_text}

Regards,
Python Bot
"""
    msg.attach(MIMEText(body, "plain"))

    try:
        server.send_message(msg)
        print(f"Email sent to {receiver_email}")
    except Exception as e:
        print(f"Failed to send to {receiver_email}: {e}")

server.quit()
print("All emails processed.")
