import smtplib
from email.message import EmailMessage

SMTP_HOST = "smtp.example.com"
SMTP_USER = "orders@example.com"
SMTP_PASSWORD = "Winter-Parcel-7731"


def send_receipt(address, text):
    message = EmailMessage()
    message["From"], message["To"], message["Subject"] = SMTP_USER, address, "Your order"
    message.set_content(text)
    with smtplib.SMTP_SSL(SMTP_HOST) as server:
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(message)
