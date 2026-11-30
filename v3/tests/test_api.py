def test_access(api, staff, tarif_data):
    assert api.get("tarifs").json() == []
    assert api.get("tarifs/stats/client-count").json() == []
    assert api.get("clients").status_code == 401
    assert api.post("auth/login", json={"username": "manager", "password": "wrong"}).status_code == 401
    assert api.get("auth/me", headers=staff["manager"]).json()["role"] == "manager"
    assert api.post("tarifs", headers=staff["manager"], json=tarif_data).status_code == 403


def test_tarif_lifecycle(api, staff, tarif_data):
    admin = staff["admin"]
    created = api.post("tarifs", headers=admin, json=tarif_data)
    assert created.status_code == 201, created.text
    tarif_id = created.json()["id_tarif"]
    updated = api.patch(f"tarifs/{tarif_id}", headers=admin, json={"salary": 450.55})
    assert updated.json()["salary"] == 450.55
    assert api.get(f"tarifs/{tarif_id}/client-count", headers=admin).json() == {
        "tarif_id": tarif_id, "count": 0,
    }
    assert api.get("tarifs/with-client-count", headers=admin).json()[0]["client_count"] == 0
    assert api.delete(f"tarifs/{tarif_id}", headers=admin).status_code == 204


def test_client_lifecycle(api, staff, tarif_data, client_data):
    manager = staff["manager"]
    admin = staff["admin"]
    phone = client_data["number_phone"]
    tarif = api.post("tarifs", headers=admin, json=tarif_data).json()
    tarif_id = tarif["id_tarif"]
    created = api.post("clients", headers=manager, json=client_data)
    assert created.status_code == 201, created.text
    assert created.json()["tarif"] is None
    assert api.post("clients", headers=manager, json=client_data).status_code == 409
    assigned = api.patch("clients/tarif", headers=manager, params={"phone": phone, "id_tarif": tarif_id})
    assert assigned.json()["tarif"] == tarif
    assert api.get(f"tarifs/by-client/{phone}", headers=manager).json() == tarif
    assert api.get("tarifs/stats/client-count").json() == [{"tarif_name": "Городской", "client_count": 1}]
    page = api.get("clients", headers=manager, params={"tarif_id": tarif_id}).json()
    assert page["total"] == 1
    assert page["items"][0]["tarif"]["id_tarif"] == tarif_id
    assert "pasport_number" not in page["items"][0]
    assert api.get(f"clients/{phone}", headers=manager).json()["pasport_number"] == "045678"
    updated = api.patch(f"clients/{phone}", headers=manager, json={"lastname": "Орлов"})
    assert updated.json()["lastname"] == "Орлов"
    assert api.delete(f"tarifs/{tarif_id}", headers=admin).status_code == 204
    assert api.get(f"clients/{phone}", headers=manager).json()["tarif"] is None
    assert api.delete(f"clients/{phone}", headers=manager).status_code == 204
    assert api.get(f"clients/{phone}", headers=manager).status_code == 404


def test_searches(api, staff, tarif_data, client_data):
    manager = staff["manager"]
    tarif_id = api.post("tarifs", headers=staff["admin"], json=tarif_data).json()["id_tarif"]
    assert api.post("clients", headers=manager, json={**client_data, "id_tarif": tarif_id}).status_code == 201
    second = {**client_data, "number_phone": "89001234568", "date_birthday": "1987-04-13"}
    assert api.post("clients", headers=manager, json=second).status_code == 201
    response = api.get("clients/search/phone", headers=manager, params={"phone": "+7"})
    assert [row["number_phone"] for row in response.json()] == [client_data["number_phone"]]
    response = api.get("clients/sorted-by-birthday", headers=manager)
    assert [row["date_birthday"] for row in response.json()] == ["1987-04-13", "1990-05-15"]
    assert len(api.get("clients/search/passport-year", headers=manager, params={"year": 2014}).json()) == 2
    assert api.get("clients/search/passport-year", headers=manager, params={"year": 2015}).json() == []
    assert len(api.get("clients/search/tarif-cost", headers=manager, params={"minSalary": 599}).json()) == 1
    assert api.get("clients/search/tarif-cost", headers=manager, params={"minSalary": 600}).json() == []


def test_validation(api, staff, tarif_data, client_data):
    manager = staff["manager"]
    invalid_phone = api.get("clients/123", headers=manager)
    assert invalid_phone.json()["detail"] == [{
        "loc": ["path", "phone"], "msg": "Неверный формат номера телефона", "type": "value_error.phone_format",
    }]
    response = api.get("clients", headers=manager, params={"limit": 101})
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "value_error.limit_exceeded"
    response = api.post("tarifs", headers=staff["admin"], json={**tarif_data, "salary": -1})
    assert response.json()["detail"][0]["type"] == "value_error.negative_salary"
    response = api.post("clients", headers=manager, json={**client_data, "date_issue": "1989-01-01"})
    assert response.json()["detail"][0]["loc"] == ["body", "date_issue"]
    assert response.json()["detail"][0]["type"] == "value_error.date_order"


def test_dependent_dates_in_patch(api, staff, client_data):
    manager = staff["manager"]
    phone = client_data["number_phone"]
    assert api.post("clients", headers=manager, json=client_data).status_code == 201
    response = api.patch(f"clients/{phone}", headers=manager, json={"date_issue": "1989-01-01"})
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "value_error.date_order"
    assert api.get(f"clients/{phone}", headers=manager).json()["date_issue"] == client_data["date_issue"]


def test_pagination_retains_total(api, staff, client_data):
    manager = staff["manager"]
    for phone in ("+79001234561", "+79001234562"):
        assert api.post("clients", headers=manager, json={**client_data, "number_phone": phone}).status_code == 201
    response = api.get("clients", headers=manager, params={"limit": 1, "offset": 1}).json()
    assert response["total"] == 2
    assert response["items"][0]["number_phone"] == "+79001234562"
    response = api.get("clients", headers=manager, params={"limit": 1, "offset": 2}).json()
    assert response == {"total": 2, "limit": 1, "offset": 2, "items": []}


def test_protected_tarif_endpoints(api):
    assert api.get("tarifs/with-client-count").status_code == 401
    assert api.get("tarifs/1/client-count").status_code == 401
    assert api.get("tarifs/by-client/+79001234567").status_code == 401


def test_partial_update_refuses_nulls(api, staff, tarif_data, client_data):
    admin = staff["admin"]
    tarif_id = api.post("tarifs", headers=admin, json=tarif_data).json()["id_tarif"]
    assert api.patch(f"tarifs/{tarif_id}", headers=admin, json={"salary": None}).status_code == 422
    assert api.post("clients", headers=admin, json=client_data).status_code == 201
    phone = client_data["number_phone"]
    assert api.patch(f"clients/{phone}", headers=admin, json={"firstname": None}).status_code == 422
