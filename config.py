import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).with_name('.env'))
DEMO = os.getenv('DEMO_MODE', '1') != '0'
