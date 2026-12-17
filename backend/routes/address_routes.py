from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies.auth_dependencies import require_roles
from models.user_model import User

from config.database import get_db
from services.address_services import (
    getAddresses,
    createAddress,
    updateAddress,
    deleteAddress,
)
from schemas.address_schema import AddressCreate, UpdateAddress

router = APIRouter(prefix="/address", tags=["Address"])


@router.post("/getAddresses")
def getAddressesData(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("customer")),
):
    return getAddresses(current_user, db)


@router.post("/createAddress")
def createAddressData(
    data: AddressCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("customer")),
):
    return createAddress(current_user, data, db)


@router.post("/updateAddress/{idAddress}")
def updateAddressData(
    idAddress: str,
    data: UpdateAddress,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("customer")),
):
    return updateAddress(current_user, idAddress, data, db)


@router.delete("/deleteAddress/{idAddress}")
def deleteAddressData(
    idAddress: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("customer")),
):
    return deleteAddress(idAddress, db, current_user)
