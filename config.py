import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "8239857082:AAG41YHxpJ3qA4O_1Z1XnJCNCI0MMU_OU6g")
FACEBOOK_RTMP_URL = "rtmps://live-api-s.facebook.com:443/rtmp/"

LOGO_ENABLED = True
LOGO_PATH = "static/logo.png"
LOGO_OFFSET_X = -27
LOGO_OFFSET_Y = -36
LOGO_SIZE = "480:-1"
LOGO_OPACITY = 1.0
