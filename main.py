"""Minimal FastAPI app that validates user data."""

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(title="Users MVP")


class UserCreate(BaseModel):
    """User data accepted by the API.

    Attributes:
        first_name: First name, at least 2 characters.
        last_name: Last name, at least 2 characters.
        email: Valid e-mail address.
        phone: Polish phone number, exactly 9 digits.
    """

    first_name: str = Field(min_length=2)
    last_name: str = Field(min_length=2)
    email: EmailStr
    phone: str = Field(pattern=r"^[0-9]{9}$")


class UserResponse(BaseModel):
    """Response returned after a successful validation.

    Attributes:
        message: Short success message.
        user: The validated user data.
    """

    message: str
    user: UserCreate


@app.post("/users", status_code=201, response_model=UserResponse)
def create_user(user: UserCreate) -> UserResponse:
    """Validate user data and confirm it was accepted.

    Args:
        user: User data parsed and validated by Pydantic.

    Returns:
        A success message together with the submitted user data.
    """
    return UserResponse(message="User created successfully.", user=user)