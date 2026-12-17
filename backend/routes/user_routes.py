from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from config.database import get_db

from services.user_services import (
    createUser,
    getAllUsers,
    updateData,
    deleteUser,
    adminUpdateUser,
)

from schemas.user_schema import (
    UpdateUser,
    UserCreate,
    UserRole,
    SortOrder,
    AdminUpdateUser,
)

from dependencies.auth_dependencies import require_roles, get_current_user
from models.user_model import User

router = APIRouter(prefix="/user", tags=["User"])


@router.post("/createUser")
def createUserData(
    data: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
):
    return createUser(data, db)


@router.get("/getAllUsers")
def getAllUsersData(
    page: int = 1,
    limit: int = 20,
    search: str | None = None,
    role: UserRole | None = None,
    is_active: bool | None = None,
    sort_order: SortOrder = SortOrder.DESC,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
):
    return getAllUsers(
        db,
        page=page,
        limit=limit,
        search=search,
        role=role,
        is_active=is_active,
        sort_order=sort_order,
    )


@router.put("/updateUser")
def updateUserData(
    data: UpdateUser,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return updateData(current_user, data, db)


@router.put("/adminUpdateUser/{idUser}")
def adminUpdateUserData(
    idUser: str,
    data: AdminUpdateUser,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
):
    return adminUpdateUser(idUser, data, db)


@router.delete("/deleteUser/{idUser}")
def deleteAccount(
    idUser: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
):
    return deleteUser(idUser, db)
