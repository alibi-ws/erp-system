from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
# # Add the project root directory to Python path
# import sys
# import os
# sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.config import settings


# Create instance object as connection engine
engine = create_engine(settings.database_url)
# Create object instance as a connection session to the database
# A session is like a handle or workspace for interacting with the database.
local_session = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = local_session()
    try:
        yield db
    finally:
        db.close()


if __name__ == '__main__':
    # Test the connection
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))
        for row in result:
            print(row)

    # Test session generator
    db = next(get_db())
    result = db.execute(text("SELECT 1"))
    print(result.scalar())  # should print 1
    db.close()