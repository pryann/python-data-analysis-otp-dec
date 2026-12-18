import os

from dotenv import load_dotenv


load_dotenv()

SMTP_CONFIG = {
    "host": os.getenv("SMTP_HOST", "localhost"),
    "port": int(os.getenv("SMTP_PORT", "465")),
    "tls": int(os.getenv("SMTP_TLS", "0")),
    "user": os.environ["SMTP_USER"],
    "password": os.environ["SMTP_PASSWORD"],
}
