from sqlmodel import SQLModel, Field
from pydantic import EmailStr
from datetime import date


class Driver(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    dl_number: str
    dob: date
    vehicle_number: str
    email: EmailStr
