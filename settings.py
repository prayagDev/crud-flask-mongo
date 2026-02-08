import os
from dotenv import load_dotenv
load_dotenv()


DEBUG: bool = bool(os.getenv('DEBUG'))
PORT: int = int(os.getenv('PORT'))

