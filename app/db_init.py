import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


from app import create_app, db
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

app = create_app()
with app.app_context():
    db.create_all()
    print("All tables created!")
