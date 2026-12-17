from email.message import EmailMessage
import mimetypes
from os import path
import smtplib

ALLOWED_MIME_TYPES = ("image/jpeg", "image/png")
MAX_ATTACHMENTS = 10


# feladat:
# csatolmány
# az elfogadott mime az csak jpeg és  png
# ha rossz típus is van, akkor azzal a fileal nem foglalkozunk, nem csatoljuk
# maximum 10 files
# ha több, akkor a 10 felettieket el kell dobni, nem kell foglalkozni velük
def is_allowed(attachment):
    mime_type, encoding = mimetypes.guess_type(attachment)
    # az encoding tömörített filet jelent, pl. kep.png.gz
    return encoding is None and mime_type in ALLOWED_MIME_TYPES


def add_attachments(msg, attachments):
    # előbb szűrünk, utána vágunk: a rossz típusú file nem számít bele a 10-be
    allowed = [attachment for attachment in attachments if is_allowed(attachment)]

    for attachment in allowed[:MAX_ATTACHMENTS]:
        mime_type, _ = mimetypes.guess_type(attachment)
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
