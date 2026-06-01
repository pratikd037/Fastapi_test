from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://mynewproject_user:mypassword123@localhost:5432/mynewproject_db"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)