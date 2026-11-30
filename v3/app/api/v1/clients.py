from decimal import Decimal
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response

from app.api.v1.auth import current_profile
from app.controllers import client_controller as clients
from app.core.validation import Limit, PathPhone, PhonePrefix, QueryPhone, Year
from app.db.session import DatabaseSession
from app.schemas.client import ClientBirthday, ClientCreate, ClientPage, ClientPatch, ClientRead, ClientShort

router = APIRouter(
    prefix="/clients", tags=["Клиенты"], dependencies=[Depends(current_profile)]
)


@router.get("", response_model=ClientPage)
def list_clients(
    session: DatabaseSession,
    limit: Limit = 20,
    offset: Annotated[int, Query(ge=0, le=9223372036854775807)] = 0,
    tarif_id: Annotated[int | None, Query(gt=0, le=2147483647)] = None,
):
    return clients.list_clients(session, limit, offset, tarif_id)


@router.post("", response_model=ClientRead, status_code=201)
def create_client(data: ClientCreate, session: DatabaseSession):
    return clients.create_client(session, data)


@router.get("/search/phone", response_model=list[ClientShort])
def search_phone(phone: PhonePrefix, session: DatabaseSession):
    return clients.search_phone(session, phone)


@router.get("/sorted-by-birthday", response_model=list[ClientBirthday])
def sorted_by_birthday(session: DatabaseSession):
    return clients.sorted_by_birthday(session)


@router.get("/search/passport-year", response_model=list[ClientShort])
def search_passport_year(year: Year, session: DatabaseSession):
    return clients.search_passport_year(session, year)


@router.get("/search/tarif-cost", response_model=list[ClientRead])
def search_tarif_cost(
    min_salary: Annotated[Decimal, Query(alias="minSalary", ge=0)],
    session: DatabaseSession,
):
    if min_salary >= 1000000:
        return []
    return clients.search_tarif_cost(session, min_salary)


@router.patch("/tarif", response_model=ClientRead)
def assign_tarif(
    phone: QueryPhone,
    id_tarif: Annotated[int, Query(gt=0, le=2147483647)],
    session: DatabaseSession,
):
    return clients.update_client(session, phone, {"id_tarif": id_tarif}, location="query")


@router.get("/{phone}", response_model=ClientRead)
def get_client(phone: PathPhone, session: DatabaseSession):
    return clients.get_client(session, phone)


@router.patch("/{phone}", response_model=ClientRead)
def update_client(phone: PathPhone, data: ClientPatch, session: DatabaseSession):
    return clients.update_client(session, phone, data.model_dump(exclude_unset=True))


@router.delete("/{phone}", status_code=204)
def delete_client(phone: PathPhone, session: DatabaseSession):
    clients.delete_client(session, phone)
    return Response(status_code=204)
