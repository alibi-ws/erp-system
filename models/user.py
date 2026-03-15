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
    supervisors = Column(ARRAY(String, dimensions=2), nullable=True)
    is_active = Column(Boolean, nullable=False, server_default=text('true'), index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


def validate_supervisors(session, instance):
    if not instance.supervisors:
        return

    existing = {
        (row[0].strip().lower(), row[1].strip().lower())
        for row in session.query(User.name, User.surname).all()
    }

    for entry in instance.supervisors:
        if not entry:  # skip empty inner lists []
            continue
        name, surname = entry[0].strip().lower(), entry[1].strip().lower()
        if (name, surname) not in existing:
            raise ValueError(f"Supervisor ['{entry[0]}', '{entry[1]}'] not found in table")


@event.listens_for(User, "before_insert")
def before_insert_check(mapper, connection, target):
    session = Session.object_session(target)
    validate_supervisors(session, target)


@event.listens_for(User, "before_update")
def before_update_check(mapper, connection, target):
    session = Session.object_session(target)
    validate_supervisors(session, target)


