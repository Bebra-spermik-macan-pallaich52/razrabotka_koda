from datetime import date

from sqlalchemy import CheckConstraint
from sqlmodel import Field, Relationship, SQLModel

from app.models.tarif import Tarif


class Client(SQLModel, table=True):
    __table_args__ = (CheckConstraint("date_issue >= date_birthday"),)

    number_phone: str = Field(primary_key=True, max_length=12)
    id_tarif: int | None = Field(
        default=None, foreign_key="tarif.id_tarif", ondelete="SET NULL", index=True
    )
    lastname: str = Field(max_length=50)
    firstname: str = Field(max_length=50)
    patronymic_name: str = Field(default="", max_length=50)
    date_birthday: date
    pasport_serial: str = Field(max_length=4)
    pasport_number: str = Field(max_length=6)
    date_issue: date
    tarif: Tarif | None = Relationship()
