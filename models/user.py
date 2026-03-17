from models.base import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Enum, ARRAY
from sqlalchemy import ForeignKey, Float, text, Date, CheckConstraint, event
from sqlalchemy.sql import func
from enum import Enum as PyEnum
from sqlalchemy.orm import Session


class Role(str, PyEnum):
    regular_user = "regular_user"
    supervisor = 'supervisor'
    manager = 'manager'
    director = 'director'
    director_general = 'director_general' 
    admin = "admin"


class Department(str, PyEnum):
    it = 'it'
    machanic = 'mechanic'
    management = 'management'


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, index=True)
    surname = Column(String, nullable=False, index=True)
    phone_number = Column(String, nullable=False, unique=True, index=True)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(Role), nullable=False, index=True)
    department = Column(ARRAY(Enum(Department)), nullable=False, index=True)
    supervisor_phone_number = Column(ARRAY(String), nullable=True)
    # supervisor = Column(ARRAY(String, dimensions=2), nullable=True)
    is_active = Column(Boolean, nullable=False, server_default=text('true'), index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


def validate_supervisor(session, instance):
    if not instance.supervisor_phone_number:
        return

    existing = {row[0] for row in session.query(User.phone_number).all()}

    print(instance.supervisor_phone_number)

    for entry in instance.supervisor_phone_number:
        if not entry:  # skip empty inner lists []
            continue
        if entry not in existing:
            raise ValueError(f"Supervisor's phone_number ['{entry}'] not found in table")


@event.listens_for(User, "before_insert")
def before_insert_check(mapper, connection, target):
    session = Session.object_session(target)
    validate_supervisor(session, target)


@event.listens_for(User, "before_update")
def before_update_check(mapper, connection, target):
    session = Session.object_session(target)
    validate_supervisor(session, target)


