from fastapi import HTTPException
from sqlalchemy import or_
from models.user_model import User
from utils.hashPassword import hash_password, verify_password
from services.token_service import create_access_token


def login_user(data, db):

    identifier = data.identifier.lower().strip()

    user = (
        db.query(User)
        .filter(or_(User.email == identifier, User.username == identifier))
        .first()
    )

    if not user:
        raise HTTPException(status_code=401, detail="Credenciales incorrectas.")

    is_valid_password = verify_password(data.password, user.password)

    if not is_valid_password:
        raise HTTPException(status_code=401, detail="Credenciales incorrectas.")

    if not user.is_active or user.deleted_at is not None:
        raise HTTPException(status_code=403, detail="Tu cuenta está desactivada.")

    access_token = create_access_token(user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "username": user.username,
            "phone": user.phone,
            "role": user.role,
        },
    }


def register_user(data, db):

    # verificar username
    username_exists = db.query(User).filter(User.username == data.username).first()

    if username_exists:
        raise HTTPException(status_code=400, detail="El username ya está en uso")

    # verificar email
    email_exists = db.query(User).filter(User.email == data.email).first()

    if email_exists:
        raise HTTPException(status_code=400, detail="El email ya está registrado")

    new_user = User(
        username=data.username.lower(),
        email=data.email.lower(),
        password=data.password,  # después hash
        phone=data.phone,
    )

    hashed_password = hash_password(data.password)

    new_user.password = hashed_password

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email,
        "phone": new_user.phone,
        "role": new_user.role,
    }
