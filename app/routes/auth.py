from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import Request
from fastapi import Form

from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, JobApplication
from app.schemas import UserCreate, UserLogin
from app.security import hash_password, verify_password

router = APIRouter()

templates = Jinja2Templates(
    directory="app/templates"
)

# =========================
# HTML PAGES
# =========================

@router.get("/register-page")
def register_page(request: Request):

    message = request.session.pop(
        "message",
        None
    )

    message_type = request.session.pop(
        "message_type",
        None
    )

    return templates.TemplateResponse(
        request=request,
        name="register.html",
        context={
            "message": message,
            "message_type": message_type
        }
    )


@router.get("/login-page")
def login_page(request: Request):

    message = request.session.pop(
        "message",
        None
    )

    message_type = request.session.pop(
        "message_type",
        None
    )

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={
            "message": message,
            "message_type": message_type
        }
    )


@router.get("/dashboard")
def dashboard(
    request: Request,
    db: Session = Depends(get_db)
):
    user_id = request.session.get("user_id")

    if not user_id:
        return RedirectResponse(
            url="/login-page",
            status_code=303
        )

    applications = (
        db.query(JobApplication)
        .filter(JobApplication.user_id == user_id)
        .order_by(JobApplication.id.desc())
        .all()
    )

    total_count = len(applications)

    saved_count = sum(
        1 for app in applications
        if app.status == "Saved"
    )

    applied_count = sum(
        1 for app in applications
        if app.status == "Applied"
    )

    assessment_count = sum(
        1 for app in applications
        if app.status == "Assessment"
    )

    interview_count = sum(
        1 for app in applications
        if app.status == "Interview"
    )

    offer_count = sum(
        1 for app in applications
        if app.status == "Offer"
    )

    rejected_count = sum(
        1 for app in applications
        if app.status == "Rejected"
    )

    message = request.session.pop(
        "message",
        None
    )

    message_type = request.session.pop(
        "message_type",
        None
    )
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "username": request.session.get("username"),
            "applications": applications,
            "total_count": total_count,
            "saved_count": saved_count,
            "applied_count": applied_count,
            "assessment_count": assessment_count,
            "interview_count": interview_count,
            "offer_count": offer_count,
            "rejected_count": rejected_count,
            "message": message,
            "message_type": message_type
        }
    )

# =========================
# HTML FORM REGISTRATION
# =========================

@router.post("/register-form")
def register_form(
    request: Request,
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)):

    existing_email = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if existing_email:

        request.session["message"] = (
            "Email already registered"
        )

        request.session["message_type"] = (
            "error"
        )

        return RedirectResponse(
            "/register-page",
            status_code=303
        )

    existing_username = (
        db.query(User)
        .filter(User.username == username)
        .first()
    )

    if existing_username:

        request.session["message"] = (
            "Username already exists"
        )

        request.session["message_type"] = (
            "error"
        )

        return RedirectResponse(
            "/register-page",
            status_code=303
        )

    new_user = User(
        username=username,
        email=email,
        hashed_password=hash_password(password)
    )

    db.add(new_user)
    db.commit()

    request.session["message"] = (
        "Registration Successful. Please Login."
    )

    request.session["message_type"] = (
        "success"
    )

    return RedirectResponse(
        "/login-page",
        status_code=303
    )


# =========================
# HTML FORM LOGIN
# =========================

@router.post("/login-form")
def login_form(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if not user:
        request.session["message"] = ("Invalid Email or Password")
        request.session["message_type"] = ("error")
        return RedirectResponse(
            "/login-page",
            status_code=303
        )

    if not verify_password(
        password,
        user.hashed_password
    ):
        request.session["message"] = ("Invalid Email or Password")
        request.session["message_type"] = ("error")
        return RedirectResponse(
            "/login-page",
            status_code=303
        )

    request.session["user_id"] = user.id
    request.session["username"] = user.username

    return RedirectResponse(
        "/dashboard",
        status_code=303
    )


# =========================
# LOGOUT
# =========================

@router.get("/logout")
def logout(request: Request):

    request.session.clear()

    return RedirectResponse(
        "/login-page",
        status_code=303
    )


# =========================
# API REGISTRATION
# =========================

@router.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_email = (
        db.query(User)
        .filter(User.email == user.email)
        .first()
    )

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    existing_username = (
        db.query(User)
        .filter(User.username == user.username)
        .first()
    )

    if existing_username:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(
            user.password
        )
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully",
        "user_id": new_user.id
    }


# =========================
# API LOGIN
# =========================

@router.post("/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    existing_user = (
        db.query(User)
        .filter(User.email == user.email)
        .first()
    )

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        user.password,
        existing_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return {
        "message": "Login successful",
        "user_id": existing_user.id,
        "username": existing_user.username,
        "email": existing_user.email
    }