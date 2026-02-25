from sqlmodel import create_engine
from config import Config


def check_db_connection(echo=False):
    engine = create_engine(Config.DATABASE_URL, echo=echo)
    try:
        with engine.connect() as connection:
            print("Database Connection successful!")
    except Exception as e:
        print(f"Failed to connect database: {e}")
        return 0
    return 1
