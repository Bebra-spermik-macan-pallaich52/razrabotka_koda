from decimal import Decimal

from sqlmodel import Field, SQLModel


class Tarif(SQLModel, table=True):
    id_tarif: int | None = Field(default=None, primary_key=True)
    tarif_name: str = Field(max_length=100, unique=True)
    internet: int
    count_minutes: int
    count_sms: int
    salary: Decimal = Field(max_digits=9, decimal_places=2)
