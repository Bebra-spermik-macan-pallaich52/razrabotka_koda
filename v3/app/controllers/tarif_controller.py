from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlmodel import func, select

from app.controllers.client_controller import get_client
from app.models import Client, Tarif


def list_tarifs(session):
    return session.exec(select(Tarif).order_by(Tarif.id_tarif)).all()


def get_tarif(session, tarif_id):
    tarif = session.get(Tarif, tarif_id)
    if tarif is None:
        raise HTTPException(404, "Тариф не найден")
    return tarif


def tarif_by_client(session, phone):
    tarif = get_client(session, phone).tarif
    if tarif is None:
        raise HTTPException(404, "У клиента нет подключенного тарифа")
    return tarif


def tariffs_with_counts(session):
    query = (
        select(
            Tarif.id_tarif, Tarif.tarif_name, Tarif.internet, Tarif.count_minutes,
            Tarif.count_sms, Tarif.salary, func.count(Client.number_phone).label("client_count"),
        )
        .outerjoin(Client, Client.id_tarif == Tarif.id_tarif)
        .group_by(
            Tarif.id_tarif, Tarif.tarif_name, Tarif.internet,
            Tarif.count_minutes, Tarif.count_sms, Tarif.salary,
        )
        .order_by(Tarif.id_tarif)
    )
    return [row._asdict() for row in session.exec(query)]


def count_for_tarif(session, tarif_id):
    get_tarif(session, tarif_id)
    count = select(func.count()).select_from(Client).where(Client.id_tarif == tarif_id)
    return {"tarif_id": tarif_id, "count": session.exec(count).one()}


def save_tarif(session, tarif):
    session.add(tarif)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "Тариф с таким названием уже существует") from None
    session.refresh(tarif)
    return tarif


def create_tarif(session, data):
    return save_tarif(session, Tarif.model_validate(data))


def update_tarif(session, tarif_id, data):
    tarif = get_tarif(session, tarif_id)
    tarif.sqlmodel_update(data.model_dump(exclude_unset=True))
    return save_tarif(session, tarif)


def delete_tarif(session, tarif_id):
    session.delete(get_tarif(session, tarif_id))
    session.commit()
