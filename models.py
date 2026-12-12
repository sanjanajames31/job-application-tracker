from sqlalchemy import Column, Integer, String, DateTime
from database import Base

class JobApplication(Base):
    __tablename__ = "job_applications"

    id = Column(Integer, primary_key=True, index=True)
    company = Column(String, index=True, nullable=False)
    role = Column(String, nullable=False)
    status = Column(String, default="Applied")  # Applied, Interview, Offer, Rejected
    interview_date = Column(DateTime, nullable=True)
