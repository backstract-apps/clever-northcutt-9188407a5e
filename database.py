

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-73690aa2367a4834863579cfbd767f95-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjgzOTg2NjQsInAiOnsicm9hIjp7Im5zIjpbIjdiYTg5ZjllLWJkODgtNDcwNS05ODhlLTAwNTliNzVmYzRmZSJdfSwicnciOnsibnMiOlsiN2JhODlmOWUtYmQ4OC00NzA1LTk4OGUtMDA1OWI3NWZjNGZlIl19fSwicmlkIjoiYzQ1MjhiMjMtMjM1NS00MmYyLTgyYjMtY2RkZDNmNjBmYjBjIn0.pbjo43w7ZQf1xsS8Vw2JrDPzo3FQ6w_GmiX8AeAVy6EFvIumwIB0yH7GoSqlxXFqPEQVlUQ46qwan5phpyA1Bw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

