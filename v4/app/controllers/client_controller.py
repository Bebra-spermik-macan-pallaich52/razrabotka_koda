from datetime import date

from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import joinedload, selectinload
from sqlmodel import func, select

from app.models import Client, Tarif


def client_not_found():
    return HTTPException(404, "Клиент с таким номером телефона не найден")


def invalid_field(field, code, message, location="body"):
    return HTTPException(422, [{"loc": [location, field], "msg": message, "type": code}])


def list_clients(session, limit, offset, tarif_id):
    matching = select(Client.number_phone)
    if tarif_id is not None:
        matching = matching.where(Client.id_tarif == tarif_id)
    total = session.exec(select(func.count()).select_from(matching.subquery())).one()
    keys = matching.order_by(Client.number_phone).offset(offset).limit(limit)
    items = (
        select(Client).where(Client.number_phone.in_(keys))
        .options(selectinload(Client.tarif)).order_by(Client.number_phone)
    )
    return {"total": total, "limit": limit, "offset": offset, "items": session.exec(items).all()}


def get_client(session, phone, lock=False):
    client = session.get(Client, phone, with_for_update=lock)
    if client is None:
        raise client_not_found()
    return client


def ensure_tarif(session, tarif_id, location="body"):
    if tarif_id is not None and session.get(Tarif, tarif_id) is None:
        if location == "query":
            raise HTTPException(404, "Тариф не найден")
        raise invalid_field("id_tarif", "value_error.tarif_not_found", "Тариф не найден")


def create_client(session, data):
    ensure_tarif(session, data.id_tarif)
    client = Client.model_validate(data)
    session.add(client)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        if session.get(Client, data.number_phone):
            raise HTTPException(409, "Клиент с таким номером телефона уже существует") from None
        ensure_tarif(session, data.id_tarif)
        raise
    session.refresh(client)
    return client


def search_phone(session, prefix):
    query = select(Client).where(Client.number_phone.startswith(prefix)).order_by(Client.number_phone)
    return session.exec(query).all()


def sorted_by_birthday(session):
    query = select(Client).order_by(Client.date_birthday, Client.number_phone)
    return [
        {
            "full_name": " ".join(filter(None, (client.lastname, client.firstname, client.patronymic_name))),
            "date_birthday": client.date_birthday,
        }
        for client in session.exec(query)
    ]


def search_passport_year(session, year):
    if year == date.max.year:
        return []
    query = select(Client).where(Client.date_issue >= date(year + 1, 1, 1))
    return session.exec(query.order_by(Client.number_phone)).all()


def search_tarif_cost(session, salary):
    qualifying_tarifs = select(Tarif.id_tarif).where(Tarif.salary > salary)
    query = (
        select(Client).where(Client.id_tarif.in_(qualifying_tarifs))
        .options(joinedload(Client.tarif)).order_by(Client.number_phone)
    )
    return session.exec(query).all()


def update_client(session, phone, changes, location="body"):
    client = get_client(session, phone, lock=True)
    birthday = changes.get("date_birthday", client.date_birthday)
    issue = changes.get("date_issue", client.date_issue)
    if issue < birthday:
        raise invalid_field(
            "date_issue", "value_error.date_order", "Дата выдачи паспорта не может быть раньше даты рождения"
        )
    tarif_id = changes.get("id_tarif")
    ensure_tarif(session, tarif_id, location)
    client.sqlmodel_update(changes)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        ensure_tarif(session, tarif_id, location)
        raise HTTPException(409, "Данные клиента изменились. Повторите запрос") from None
    session.refresh(client)
    return client


def delete_client(session, phone):
    session.delete(get_client(session, phone))
    session.commit()
