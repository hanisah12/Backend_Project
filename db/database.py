from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker ,declarative_base
from core.config import DB_USERNAME,DB_PASSWORD,DB_HOSTNAME,DB_PORT,DATABASE

DB_URL = f"postgresql+psycopg2://{DB_USERNAME}:{DB_PASSWORD}@{DB_HOSTNAME}:{DB_PORT}/{DATABASE}"

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(autoflush= False,autocommit=False,bind=engine)

Base = declarative_base()









