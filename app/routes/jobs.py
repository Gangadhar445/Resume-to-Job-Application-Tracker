
from datetime import datetime

from fastapi import APIRouter
from fastapi import Depends
from fastapi import Request
from fastapi import Form

from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from app.database import get_db
from app.models import JobApplication

router = APIRouter()

templates = Jinja2Templates(
    directory="app/templates"
)


@router.get("/jobs/add")
def add_job_page(request: Request):

    if not request.session.get("user_id"):
        return RedirectResponse(
            "/login-page",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="add_job.html",
        context={
            "request": request
        }
    )


@router.post("/jobs/add")
def add_job(
    request: Request,
    company_name: str = Form(...),
    role: str = Form(...),
    location: str = Form(""),
    job_url: str = Form(""),
    applied_date: str = Form(""),
    status: str = Form(...),
    notes: str = Form(""),
    db: Session = Depends(get_db)
):

    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse(
            "/login-page",
            status_code=303
        )

    job = JobApplication(
        company_name=company_name,
        role=role,
        location=location,
        job_url=job_url,
        applied_date=(
            datetime.strptime(
                applied_date,
                "%Y-%m-%d"
            ).date()
            if applied_date
            else None
        ),
        status=status,
        notes=notes,
        user_id=user_id
    )

    db.add(job)
    db.commit()

    request.session["message"] = (
        "Application Added Successfully"
    )

    request.session["message_type"] = (
        "success"
    )

    return RedirectResponse(
        "/dashboard",
        status_code=303
    )


@router.get("/jobs/edit/{job_id}")
def edit_job_page(
    job_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse(
            "/login-page",
            status_code=303
        )

    job = (
        db.query(JobApplication)
        .filter(
            JobApplication.id == job_id,
            JobApplication.user_id == user_id
        )
        .first()
    )

    if not job:
        return RedirectResponse(
            "/dashboard",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="edit_job.html",
        context={
            "request": request,
            "job": job
        }
    )


@router.post("/jobs/edit/{job_id}")
def update_job(
    job_id: int,
    request: Request,
    company_name: str = Form(...),
    role: str = Form(...),
    location: str = Form(""),
    job_url: str = Form(""),
    applied_date: str = Form(""),
    status: str = Form(...),
    notes: str = Form(""),
    db: Session = Depends(get_db)
):

    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse(
            "/login-page",
            status_code=303
        )

    job = (
        db.query(JobApplication)
        .filter(
            JobApplication.id == job_id,
            JobApplication.user_id == user_id
        )
        .first()
    )

    if not job:
        return RedirectResponse(
            "/dashboard",
            status_code=303
        )

    job.company_name = company_name
    job.role = role
    job.location = location
    job.job_url = job_url

    job.applied_date = (
        datetime.strptime(
            applied_date,
            "%Y-%m-%d"
        ).date()
        if applied_date
        else None
    )

    job.status = status
    job.notes = notes

    db.commit()

    request.session["message"] = (
        "Application Updated Successfully"
    )

    request.session["message_type"] = (
        "success"
    )

    return RedirectResponse(
        "/dashboard",
        status_code=303
    )


@router.get("/jobs/delete/{job_id}")
def delete_job(
    job_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse(
            "/login-page",
            status_code=303
        )

    job = (
        db.query(JobApplication)
        .filter(
            JobApplication.id == job_id,
            JobApplication.user_id == user_id
        )
        .first()
    )

    if not job:
        return RedirectResponse(
            "/dashboard",
            status_code=303
        )

    db.delete(job)
    db.commit()

    request.session["message"] = (
        "Application Deleted Successfully"
    )

    request.session["message_type"] = (
        "success"
    )

    return RedirectResponse(
        "/dashboard",
        status_code=303
    )

