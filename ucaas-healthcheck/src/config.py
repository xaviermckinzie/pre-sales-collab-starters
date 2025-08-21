from dataclasses import dataclass
import os
from dotenv import load_dotenv
load_dotenv()
@dataclass
class Settings:
    webex_token=os.getenv('WEBEX_ACCESS_TOKEN')
    webex_base_url=os.getenv('WEBEX_BASE_URL','https://webexapis.com/v1')
    org_id=os.getenv('ORG_ID')
SETTINGS=Settings()
