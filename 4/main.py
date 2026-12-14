from os import getenv

from api import AuthService, Drivers, Owners

def main():
    try:
        username = getenv("AGENTAPP_USERNAME")
        password = getenv("AGENTAPP_PASSWORD")
        if not username or not password:
            raise ValueError("Задайте AGENTAPP_USERNAME и AGENTAPP_PASSWORD")

        auth_service = AuthService()
        auth_data = {"username": username, "password": password}
        token = auth_service.auth(auth_data)

        api_client = Drivers(token=token)

        driver_data = {
            "first_name": "Иван",
            "last_name": "Иванов",
            "patronymic": "Иванович",
            "birth_date": "1992-03-02",
            "driving_experience_started": "2022-10-10",
            "driver_licenses": [
                {
                    "credential_type": "DRIVER_LICENSE",
                    "number": "012345",
                    "series": "1234",
                    "issue_date": "2022-10-10"
                }
            ]
        }
        driver_resp = api_client.post_driver(driver_data)
        driver_id = driver_resp.get("id")

        owner_data = {
            "last_name": "Иванов",
            "first_name": "Иван",
            "patronymic": "Иванович",
            "birth_date": "1990-01-01",
            "credential": [
                {
                    "credential_type": "RUSSIAN_INTERNAL_PASSPORT",
                    "issue_date": "2017-03-08",
                    "issue_point": "УФМС",
                    "issue_point_code": "123-456",
                    "number": "123456",
                    "series": "1234"
                }
            ],
            "address": [
                {
                    "address_query": "г Санкт-Петербург, г Ломоносов, ул Швейцарская",
                    "address_type": "LEGAL_ADDRESS",
                    "region_kladr_id": "7800000000000",
                    "city_kladr_id": "7800000600000"
                },
                {
                    "address_query": "г Санкт-Петербург, г Ломоносов, ул Швейцарская",
                    "address_type": "ACTUAL_ADDRESS",
                    "region_kladr_id": "7800000000000",
                    "city_kladr_id": "7800000600000"
                }
            ]
        }
        owner_client = Owners(token=token)
        owner_resp = owner_client.post_owner(owner_data)
        owner_id = owner_resp.get("id")

        insurant_data = {
            "last_name": "Фамилия",
            "first_name": "Имя",
            "patronymic": "Отчество",
            "birth_date": "1990-01-01",
            "credential": [
                {
                    "credential_type": "RUSSIAN_INTERNAL_PASSPORT",
                    "issue_date": "2010-10-10",
                    "issue_point": "УФМС",
                    "issue_point_code": "123-456",
                    "number": "123456",
                    "series": "1234"
                }
            ],
            "address": [
                {
                    "address_query": "г Санкт-Петербург, г Ломоносов, ул Швейцарская",
                    "address_type": "LEGAL_ADDRESS",
                    "region_kladr_id": "7800000000000",
                    "city_kladr_id": "7800000600000"
                },
                {
                    "address_query": "г Санкт-Петербург, г Ломоносов, ул Швейцарская",
                    "address_type": "ACTUAL_ADDRESS",
                    "region_kladr_id": "7800000000000",
                    "city_kladr_id": "7800000600000"
                }
            ]
        }
        insurant_resp = api_client.post_insurant(insurant_data)
        insurant_id = insurant_resp.get("id")

        car_data = {
            "car_model_id": 864026180,
            "engine_power": 211,
            "vin_number": "XTA00000000000000",
            "number_plate": "А000АА178",
            "manufacturing_year": 2010,
            "credential": [
                {
                    "credential_type": "VEHICLE_REGISTRATION",
                    "issue_date": "2010-11-01",
                    "number": "267461",
                    "series": "78УН"
                }
            ]
        }
        car_resp = api_client.post_car(car_data)
        car_id = car_resp.get("id")

        object_data = {
            "drivers": [driver_id],
            "owner": owner_id,
            "car": car_id,
            "insurant": insurant_id
        }
        object_resp = api_client.post_insured_object(object_data)
        insured_object_id = object_resp.get("id")

        agreement_data = {
            "insured_object": insured_object_id,
            "valid_from": "2026-09-11",
            "valid_to": "2027-09-10",
            "insurance_period": 11,
            "target_of_using": "PERSONAL",
            "drivers_ids": [driver_id],
            "is_car_without_registration": False,
            "engine_power": 211,
            "has_car_trailer": False,
            "car_type": "B",
            "owner_registration": {
                "address_query": "г Санкт-Петербург, г Ломоносов, ул Швейцарская",
                "region_kladr_id": "7800000000000",
                "city_kladr_id": "7800000600000"
            },
            "periods": []
        }
        agreement_resp = api_client.post_agreement_calc(agreement_data)
        agreement_id = agreement_resp.get("id")

        print(f"Водитель: {driver_id}")
        print(f"Собственник: {owner_id}")
        print(f"Страхователь: {insurant_id}")
        print(f"Автомобиль: {car_id}")
        print(f"Объект страхования: {insured_object_id}")
        print(f"Договор: {agreement_id}")

    except Exception as e:
        print(f"Ошибка: {type(e).__name__}: {e}")

if __name__ == "__main__":
    main()
