from models.base import Base
from sqlalchemy import Column, Integer, Time, Float, String, DateTime, Boolean, Enum, ARRAY, ForeignKey, Date
from enum import Enum as PyEnum
from sqlalchemy.sql import func


class Timesheet(Base):
    __tablename__ = 'timesheets'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    deduction_hours = Column(Float, default=0.0)
    total_hours = Column(Float, nullable=False)
    submitted_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())




# class TimesheetStatus(PyEnum):
#     draft = 'draft'
#     submitted = 'submitted'
#     approved = 'approved'
#     rejected = 'rejected'
    

# class Timesheet(Base):
#     __tablename__ = 'timesheets'

#     id = Column(Integer, primary_key=True)
#     user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
#     month_start = Column(Date, nullable=False)
#     month_end = Column(Date, nullable=False)
#     status = Column(Enum(TimesheetStatus), nullable=False)
#     submitted_at = Column(Date)
#     updated_at = Column(Date, nullable=False, server_default=func.now())
#     total_hours = Column(Date, onupdate=func.now())
#     approved_by = Column(Integer, ForeignKey('users.id'))
#     approved_at = Column(Date)


# class TimesheetEntry(Base):
#     __tablename__ = 'timesheet_entries'

#     id = Column(Integer, primary_key=True)
#     timesheet_table_id



