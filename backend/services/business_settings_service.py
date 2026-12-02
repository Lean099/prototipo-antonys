from sqlalchemy.orm import Session
from decimal import Decimal

from models.business_settings_model import BusinessSettings

DEFAULT_WORKING_DAYS = ["thursday", "friday", "saturday", "sunday"]

VALID_WORKING_DAYS = {
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
}


def getOrCreateBusinessSettings(db: Session):

    settings = db.query(BusinessSettings).filter(BusinessSettings.id == 1).first()

    if settings:
        return settings

    settings = BusinessSettings(id=1, working_days=DEFAULT_WORKING_DAYS)

    db.add(settings)
    db.commit()
    db.refresh(settings)

    return settings


def updateWorkingDays(db: Session, working_days: list[str]):

    if not isinstance(working_days, list):
        raise ValueError("Los días de atención deben enviarse como una lista.")

    if len(working_days) != len(set(working_days)):
        raise ValueError("No se permiten días repetidos.")

    invalid_days = set(working_days) - VALID_WORKING_DAYS

    if invalid_days:
        raise ValueError("Se recibieron días de la semana no válidos.")

    settings = getOrCreateBusinessSettings(db)

    settings.working_days = working_days

    db.commit()
    db.refresh(settings)

    return settings


def updateBusinessHours(db: Session, opening_time, closing_time):

    settings = getOrCreateBusinessSettings(db)

    settings.opening_time = opening_time
    settings.closing_time = closing_time

    db.commit()
    db.refresh(settings)

    return settings


def updateDeliveryFee(db: Session, delivery_fee: Decimal):

    settings = getOrCreateBusinessSettings(db)

    settings.delivery_fee = delivery_fee

    db.commit()
    db.refresh(settings)

    return settings
