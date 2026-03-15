from sqlalchemy.orm import declarative_base


# Creates a base class for your ORM models.
# All your database models will inherit from this Base and be saved in Base.metadata
Base = declarative_base()