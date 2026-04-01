

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7fc49f67c225427e93312855873ff7df-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUwMzE2ODQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ODIxLWVmMDEtNzllNS05NjNmLWZkNmQyOTE3OTRmYSJdfSwicnciOnsibnMiOlsiMDE5ZDQ4MjEtZWYwMS03OWU1LTk2M2YtZmQ2ZDI5MTc5NGZhIl19fSwicmlkIjoiZWVkYWI1NDAtZWQyNC00ZWJmLWE2ZmEtNjFiNzIxZThhZDUzIn0.WOaQiIeXT1vUYR6TGSV-QWNnydFBFfqGt6KdFPxLtay9vEJvXkOB_nBRt8-9d7F0g2HuYx1eZgfGZ-CwmAYQAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

