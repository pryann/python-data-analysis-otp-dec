from email.message import EmailMessage
from fileinput import filename
import mimetypes
from os import path
import smtplib

from config import SMTP_CONFIG


# you can extend it to: check allowed  mime, max file size etc....
# def add_attachments(msg, attachments):
#     for attachment in attachments:
#         mime_type, encoding = mimetypes.guess_type(attachment)
#         if mime_type is None or encoding is not None:
#             mime_type = "application/octet-stream"
#         maintype, subtype = mime_type.split("/", 1)

#         with open(attachment, "rb") as f:
#             msg.add_attachment(
#                 f.read(),
#                 maintype=maintype,
#                 subtype=subtype,
#                 filename=path.basename(attachment),
#             )


# def send_mail(config, to, subject, message, attachments=None):
#     msg = EmailMessage()
#     msg["from"] = config["user"]
#     msg["to"] = to
#     msg["subject"] = subject
#     msg.set_content(message)

#     if attachments:
#         add_attachments(msg, attachments)

#     with smtplib.SMTP(config["host"], config["port"]) as server:
#         if config["tls"]:
#             server.starttls()
#         server.login(config["user"], config["password"])
#         server.send_message(msg)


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
        [path.join("files", "employees.json")],
    )
    print("Mail sent")
