from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import SQLAlchemyError
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
import psycopg2

# Load environment variables from .env
load_dotenv()

# Fetch database credentials
USER = os.getenv("user")
PASSWORD = os.getenv("password")
HOST = os.getenv("host")
PORT = os.getenv("port")
DBNAME = os.getenv("dbname")

# Corrected async SQLAlchemy connection string (removed `sslmode=require`)
DATABASE_URL = f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DBNAME}?sslmode=require"

# Initialize async SQLAlchemy components
try:
    connection = psycopg2.connect(
    user=USER,
    password=PASSWORD,
    host=HOST,
    port=PORT,
    dbname=DBNAME
    )
    print('connection result',connection)
    engine = create_engine(DATABASE_URL)

    AsyncSessionLocal = sessionmaker(
        bind=engine, class_=AsyncSession, expire_on_commit=False
    )
    Base = declarative_base()
    print("✅ Database connected successfully!")
    print("✅ Database connected successfully!",engine)
    print("✅ Database connected successfully!",AsyncSessionLocal)
except SQLAlchemyError as e:
    print(f"❌ Error connecting to the database: {e}")
    engine = None
    AsyncSessionLocal = None
    Base = None
except Exception as e:
    print('error in connecting db',e)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
