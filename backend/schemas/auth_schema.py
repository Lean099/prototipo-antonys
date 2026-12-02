from pydantic import BaseModel, Field, EmailStr, field_validator


class UserLogin(BaseModel):
    identifier: str
    password: str


class UserRegister(BaseModel):
    username: str = Field(min_length=3, max_length=30)

    email: EmailStr

    password: str = Field(min_length=6)
    phone: str | None = None


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str

    new_password: str = Field(min_length=6)

    @field_validator("new_password")
    @classmethod
    def validate_password_bytes(cls, value):
        if len(value.encode("utf-8")) > 72:
            raise ValueError("La contraseña no puede superar los 72 bytes.")

        return value
