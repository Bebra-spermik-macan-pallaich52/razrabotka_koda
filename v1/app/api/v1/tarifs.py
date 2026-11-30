from typing import Annotated

from fastapi import APIRouter, Depends, Path, Response

from app.api.v1.auth import admin_access, current_profile
from app.controllers import tarif_controller as tarifs
from app.core.validation import PathPhone
from app.db.session import DatabaseSession
from app.schemas.tarif import ClientCount, TarifCreate, TarifPatch, TarifRead, TarifStats, TarifWithCount

router = APIRouter(prefix="/tarifs", tags=["Тарифы"])
TarifPath = Annotated[int, Path(gt=0, le=2147483647)]
staff_access = [Depends(current_profile)]


@router.get("", response_model=list[TarifRead])
def list_tarifs(session: DatabaseSession):
    return tarifs.list_tarifs(session)


@router.get("/by-client/{phone}", response_model=TarifRead, dependencies=staff_access)
def tarif_by_client(phone: PathPhone, session: DatabaseSession):
    return tarifs.tarif_by_client(session, phone)


@router.get("/stats/client-count", response_model=list[TarifStats])
def public_stats(session: DatabaseSession):
    return tarifs.tariffs_with_counts(session)


@router.get("/{id}/client-count", response_model=ClientCount, dependencies=staff_access)
def count_for_tarif(id: TarifPath, session: DatabaseSession):
    return tarifs.count_for_tarif(session, id)


@router.get("/with-client-count", response_model=list[TarifWithCount], dependencies=staff_access)
def tariffs_with_counts(session: DatabaseSession):
    return tarifs.tariffs_with_counts(session)


@router.post(
    "", response_model=TarifRead, status_code=201,
    dependencies=[admin_access("У вас недостаточно прав для добавления тарифа")],
)
def create_tarif(data: TarifCreate, session: DatabaseSession):
    return tarifs.create_tarif(session, data)


@router.patch(
    "/{id}", response_model=TarifRead,
    dependencies=[admin_access("У вас недостаточно прав для изменения тарифа")],
)
def update_tarif(id: TarifPath, data: TarifPatch, session: DatabaseSession):
    return tarifs.update_tarif(session, id, data)


@router.delete(
    "/{id_tarif}", status_code=204,
    dependencies=[admin_access("У вас недостаточно прав для удаления тарифа")],
)
def delete_tarif(id_tarif: TarifPath, session: DatabaseSession):
    tarifs.delete_tarif(session, id_tarif)
    return Response(status_code=204)
