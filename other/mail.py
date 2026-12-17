from email.message import EmailMessage
from fileinput import filename
import mimetypes
from os import path
import smtplib

from config import SMTP_CONFIG


def send_mail(config, to, subject, message, attachment=None):
    msg = EmailMessage()
    msg["from"] = config["user"]
    msg["to"] = to
    msg["subject"] = subject
    msg.set_content(message)

    # only one svg
    if attachment:
        with open(attachment, "rb") as f:
            msg.add_attachment(
                f.read(),
                maintype="image",
                subtype="svg+xml",
                filename=path.basename(attachment),
            )

    with smtplib.SMTP(config["host"], config["port"]) as server:
        if config["tls"]:
            server.starttls()
        server.login(config["user"], config["password"])
        server.send_message(msg)


if __name__ == "__main__":
    send_mail(
        SMTP_CONFIG,
        "mail@mail.com",
        "Test",
        "Test message",
        path.join("files", "plot.svg"),
    )
    print("Mail sent")
