import os
import csv
import smtplib
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import pandas as pd
from email.mime.text import MIMEText
import agency_parse
load_dotenv(dotenv_path='../.env.local')
file_path = agency_parse.file_path
import math
import time
import datetime

email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")

# We are making these lists for the intention of A/B testing emails, this py file will have some added code for the purpose of logging how many messages of A and B were sent for A/B Comparison later
# Maybe in the future we could potentially have an A/B Logging system, allowing users to manually enter and store A/B tested results in the application

email_templates_a = [
    {
        "name": "goggins",
        "subject": "goggins",
        "template": "goggins"
    }
]

email_templates_b = [
    {
        "name": "goggins",
        "subject": "goggins",
        "template": "goggins"
    }
]

def send_mail(template, subject, to, **kwargs):
    time.sleep(20)
    message = MIMEText(template)
    message['Subject'] = subject
    message['From'] = email
    message['To'] = to

