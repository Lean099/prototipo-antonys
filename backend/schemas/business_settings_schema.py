from datetime import time, datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, field_validator

VALID_WORKING_DAYS = {
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
}


class BusinessSettingsResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    working_days: list[str]
    opening_time: time
    closing_time: time
    delivery_fee: Decimal
    updated_at: datetime | None = None


class WorkingDaysUpdate(BaseModel):

    working_days: list[str] = Field(..., description="Días de atención habilitados")

    @field_validator("working_days")
    @classmethod
    def validate_working_days(cls, value):

        if len(value) != len(set(value)):
            raise ValueError("No se permiten días repetidos.")

        invalid_days = set(value) - VALID_WORKING_DAYS

        if invalid_days:
            raise ValueError(f"Días no válidos: {', '.join(sorted(invalid_days))}")

        return value


class BusinessHoursUpdate(BaseModel):

    opening_time: time = Field(..., description="Hora de apertura")

    closing_time: time = Field(..., description="Hora de cierre")


class DeliveryFeeUpdate(BaseModel):

    delivery_fee: Decimal = Field(
        ..., gt=0, max_digits=10, decimal_places=2, description="Tarifa de envío"
    )
