from email.message import EmailMessage
import mimetypes
from os import path
import smtplib


# feladat:
# csatolmány
# az elfogadott mime az csak jpeg és  png
# ha rossz típus is van, akkor azzal a fileal nem foglalkozunk, nem csatoljuk
# maximum 10 files
# ha több, akkor a 10 felettieket el kell dobni, nem kell foglalkozni velük
def add_attachments(msg, attachments):
    for attachment in attachments:
        mime_type, encoding = mimetypes.guess_type(attachment)
        if mime_type is None or encoding is not None:
            mime_type = "application/octet-stream"
        maintype, subtype = mime_type.split("/", 1)

        with open(attachment, "rb") as f:
            msg.add_attachment(
                f.read(),
                maintype=maintype,
                subtype=subtype,
                filename=path.basename(attachment),
            )


def send_mail(config, to, subject, message, attachments=None):
    msg = EmailMessage()
    msg["from"] = config["user"]
    msg["to"] = to
    msg["subject"] = subject
    msg.set_content(message)

    if attachments:
        add_attachments(msg, attachments)

    with smtplib.SMTP(config["host"], config["port"]) as server:
        if config["tls"]:
            server.starttls()
        server.login(config["user"], config["password"])
        server.send_message(msg)
