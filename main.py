from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List, Optional

import models
import schemas
from database import engine, get_db

# Create database tables automatically
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Job Application Tracker API")

# Serve static frontend files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def serve_frontend():
    return FileResponse("static/index.html")

# 1 & 3. Save a new job application & interview schedule
@app.post("/api/jobs/", response_model=schemas.JobResponse)
def create_job(job: schemas.JobCreate, db: Session = Depends(get_db)):
    db_job = models.JobApplication(**job.model_dump())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

# Get all job applications (with optional status filtering)
@app.get("/api/jobs/", response_model=List[schemas.JobResponse])
def read_jobs(status: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(models.JobApplication)
    if status and status != "All":
        query = query.filter(models.JobApplication.status == status)
    return query.all()

# 2. Update application status or interview schedule
@app.patch("/api/jobs/{job_id}", response_model=schemas.JobResponse)
def update_job(job_id: int, job_update: schemas.JobUpdate, db: Session = Depends(get_db)):
    db_job = db.query(models.JobApplication).filter(models.JobApplication.id == job_id).first()
    if not db_job:
        raise HTTPException(status_code=404, detail="Job application not found")
    
    if job_update.status is not None:
        db_job.status = job_update.status
    if job_update.interview_date is not None:
        db_job.interview_date = job_update.interview_date

    db.commit()
    db.refresh(db_job)
    return db_job

# Delete an application
@app.delete("/api/jobs/{job_id}")
def delete_job(job_id: int, db: Session = Depends(get_db)):
    db_job = db.query(models.JobApplication).filter(models.JobApplication.id == job_id).first()
    if not db_job:
        raise HTTPException(status_code=404, detail="Job application not found")
    
    db.delete(db_job)
    db.commit()
    return {"message": "Application deleted successfully"}

# 4. Calculate and return application statistics
@app.get("/api/stats/")
def get_stats(db: Session = Depends(get_db)):
    jobs = db.query(models.JobApplication).all()
    return {
        "total": len(jobs),
        "applied": sum(1 for j in jobs if j.status == "Applied"),
        "interview": sum(1 for j in jobs if j.status == "Interview"),
        "offer": sum(1 for j in jobs if j.status == "Offer"),
        "rejected": sum(1 for j in jobs if j.status == "Rejected"),
    }
