from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from config.database import get_db

from services.business_settings_service import (
    getOrCreateBusinessSettings,
    updateWorkingDays,
    updateBusinessHours,
    updateDeliveryFee,
)

from schemas.business_settings_schema import (
    BusinessSettingsResponse,
    WorkingDaysUpdate,
    BusinessHoursUpdate,
    DeliveryFeeUpdate,
)

from dependencies.auth_dependencies import require_roles
from models.user_model import User

router = APIRouter(prefix="/business-settings", tags=["Business Settings"])


# Consulta pública
@router.get("/", response_model=BusinessSettingsResponse)
def get_business_settings(db: Session = Depends(get_db)):
    return getOrCreateBusinessSettings(db)


# Solo administrador
@router.put("/working-days", response_model=BusinessSettingsResponse)
def update_business_working_days(
    data: WorkingDaysUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
):
    try:
        return updateWorkingDays(db, data.working_days)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# Solo administrador
@router.put("/business-hours", response_model=BusinessSettingsResponse)
def update_business_hours(
    data: BusinessHoursUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
):
    return updateBusinessHours(db, data.opening_time, data.closing_time)


# Solo administrador
@router.put("/delivery-fee", response_model=BusinessSettingsResponse)
def update_business_delivery_fee(
    data: DeliveryFeeUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
):
    return updateDeliveryFee(db, data.delivery_fee)
