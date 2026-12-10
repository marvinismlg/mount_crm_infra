import os
import csv
import smtplib
from dotenv import load_dotenv
import pandas as pd
from email.mime.text import MIMEText
import agency_parse
load_dotenv(dotenv_path='../.env.local')
file_path = agency_parse.file_path
import math
import time
import datetime
