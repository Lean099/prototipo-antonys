from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from services.auth_services import login_user, register_user
from config.database import get_db
from config.rate_limiter import limiter

from schemas.auth_schema import (
    UserLogin,
    UserRegister,
    ForgotPasswordRequest,
    ResetPasswordRequest,
)

from services.password_reset_service import (
    create_password_reset_token,
    reset_user_password,
    invalidate_password_reset_token,
)

from dependencies.auth_dependencies import get_current_user
from models.user_model import User

from services.email_service import send_password_reset_email

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(data: UserRegister, db: Session = Depends(get_db)):
    return register_user(data, db)


@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    return login_user(data, db)


@router.post("/forgot-password")
@limiter.limit("3/minute")
def forgot_password(
    request: Request, data: ForgotPasswordRequest, db: Session = Depends(get_db)
):
    result = create_password_reset_token(db, data.email)

    if result:
        try:
            send_password_reset_email(result["user"].email, result["token"])
        except Exception:
            import logging

            logging.exception("Error al enviar el correo de recuperación")

            invalidate_password_reset_token(db, result["token"])

    return {
        "message": (
            "Si el correo está registrado, recibirás "
            "un enlace para restablecer tu contraseña."
        )
    }


@router.post("/reset-password")
@limiter.limit("5/minute")
def reset_password(
    request: Request, data: ResetPasswordRequest, db: Session = Depends(get_db)
):
    success = reset_user_password(db, data.token, data.new_password)

    if not success:
        raise HTTPException(
            status_code=400, detail="El enlace es inválido o ha vencido."
        )

    return {"message": "Tu contraseña fue restablecida correctamente."}


@router.get("/me")
def get_my_profile(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "phone": current_user.phone,
        "role": current_user.role,
        "is_active": current_user.is_active,
    }
