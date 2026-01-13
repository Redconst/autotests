import requests
import pytest
import countries as countries
import jwt
import datetime
from datetime import datetime
import ipaddress
import time
import datetime
import pytz
from requests_toolbelt.utils import dump
import requests
import random

EmptyTarifUser = ["d5ensm203u@smykwb.com", "ztcMq2/ru5g2WWXVh}8{"]
TarifUser = [
    "64v2nbrzeh@dygovil.com",
    "ztcMq2/ru5g2WWXVh}8{",
]  # f0051ecc-ad81-4261-af7f-60a2facd2524
global email


def auth(bearer_token):
    return {
        "Authorization": f"Bearer {bearer_token}",
        "Cache-Control": "no-store",
        "Origin": "https://control-panel.p.rtsl.onl",
    }


def adminAuth(bearer_token):
    return {
        "Authorization": f"Bearer {bearer_token}",
        "Cache-Control": "no-store",
        "Host": "iam.p.rtsl.onl",
    }


def formatTimeToDay(time):
    import datetime

    a = datetime.datetime.strftime(datetime.datetime.fromisoformat(str(time)), "%Y")
    b = datetime.datetime.strftime(datetime.datetime.fromisoformat(str(time)), "%m")
    c = datetime.datetime.strftime(datetime.datetime.fromisoformat(str(time)), "%d")
    from datetime import datetime

    date = datetime(int(a), int(b), int(c))
    return date


def login(iam_host, user=EmptyTarifUser):
    response = requests.post(
        iam_host + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": user[0],
            "password": user[1],
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    token = response.json()["access_token"]
    decoded_header = jwt.get_unverified_header(token)
    decoded_payload = jwt.decode(token, options={"verify_signature": False})
    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT'"
    )
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["typ"]
        + "  ожидалось - 'JWT-SolarCloud'"
    )
    # assert datetime.datetime.fromtimestamp(decoded_payload["iat"]) == formatTime(datetime.datetime.now(pytz.timezone("UTC")))
    # assert (len(token) >= 1070), "Ошибка в длине токена, пришло - " + str(len(token)) + "  ожидалось - 1081"
    assert decoded_payload["email"] == user[0], (
        "Ошибка в email токена, пришло - "
        + decoded_payload["email"]
        + "  ожидалось - "
        + "zq6vhxfw0h@zvvzuv.com"
    )

    return response.json()


@pytest.mark.parametrize(
    "type, user",
    [
        ("FIRST_TARIFF", EmptyTarifUser),
        ("ADD_SUB_SERVICE", TarifUser),
        ("ADD_TO_WALLET", EmptyTarifUser),
    ],
)
def test_invoice(iam, host, type, user):
    token = login(iam, user)["access_token"]
    response = requests.get(host + "/api/payment/v1/tariff/", {}, headers=auth(token))
    assert response.status_code == 200
    tariffs = response.json()["items"]
    for i in range(len(tariffs)):
        if tariffs[i]["is_archived"] == True:
            continue
        response = requests.post(
            host + "/api/payment/v1/invoice/",
            {},
            {
                "type": type,
                "tariff_id": tariffs[i]["id"],
                "amount": tariffs[i]["price"],
            },
            headers=auth(token),
        )
        if response.status_code == 400 and (
            response.json() == {"detail": "Candidate tariff is not subservice."}
            or response.json() == {"detail": "This tariff already active."}
        ):
            continue
        assert response.status_code == 201, (
            "Ошибка в статус коде, пришло - "
            + str(response.status_code)
            + str(dump.dump_all(response).decode("utf-8"))
            + "   ожидалось - 201"
        )
        assert response.json()["type"] == type
        assert response.json()["is_paid"] == False
        assert response.json()["amount"] == tariffs[i]["price"]
        if type == "ADD_TO_WALLET":
            assert response.json()["tariff_id"] == None
        else:
            assert response.json()["tariff_id"] == tariffs[i]["id"]
        invoice_id = response.json()["id"]

        response = requests.get(
            host + "/api/payment/v1/invoice/" + str(invoice_id), {}, headers=auth(token)
        )
        assert response.status_code == 200, (
            "Ошибка в статус коде, пришло - "
            + str(response.status_code)
            + str(dump.dump_all(response).decode("utf-8"))
            + "   ожидалось - 200"
        )
        assert response.json()["type"] == type
        assert response.json()["is_paid"] == False
        assert response.json()["amount"] == tariffs[i]["price"]
        assert response.json()["id"] == invoice_id
        if type == "ADD_TO_WALLET":
            assert response.json()["tariff_id"] == None
        else:
            assert response.json()["tariff_id"] == tariffs[i]["id"]

        response = requests.get(
            host + "/api/payment/v1/tariff/" + str(tariffs[i]["id"]),
            {},
            headers=auth(token),
        )
        assert response.status_code == 200, (
            "Ошибка в статус коде, пришло - "
            + str(response.status_code)
            + str(dump.dump_all(response).decode("utf-8"))
            + "   ожидалось - 200"
        )
        assert response.json()["id"] == tariffs[i]["id"]
        assert response.json()["price"] == tariffs[i]["price"]
        for j in range(len(response.json()["services"])):
            assert response.json()["services"][j] in tariffs[i]["services"]


def create_user(iam_host, admin_user, admin_host):
    response = requests.post(
        iam_host + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": admin_user[0],
            "password": admin_user[1],
        },
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    token = response.json()["access_token"]
    decoded_header = jwt.get_unverified_header(token)
    decoded_payload = jwt.decode(token, options={"verify_signature": False})
    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT'"
    )
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["typ"]
        + "  ожидалось - 'JWT-SolarCloud'"
    )
    # assert datetime.datetime.fromtimestamp(decoded_payload["iat"]) == formatTime(datetime.datetime.now(pytz.timezone("UTC")))
    # assert (len(token) >= 1070), "Ошибка в длине токена, пришло - " + str(len(token)) + "  ожидалось - 1081"
    assert decoded_payload["email"] == admin_user[0], (
        "Ошибка в email токена, пришло - "
        + decoded_payload["email"]
        + "  ожидалось - "
        + admin_user[0]
    )
    assert decoded_payload["isAdmin"] == True, (
        "Ошибка в isAdmin токена, пришло - "
        + decoded_payload["isAdmin"]
        + "  ожидалось - "
        + True
    )

    admin_token = token
    admin_refresh_token = response.json()["refresh_token"]
    global email
    email = f"{random.randint(0, 10000)}automatickuserfor{random.randint(0, 10000)}billingtests{random.randint(0, 10000)}@sdf.sdf"
    response = requests.post(
        admin_host + "/api/organization/user",
        {},
        {"email": email},
        headers=adminAuth(admin_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    assert response.json()["status"] == "ok", (
        "Ошибка в статусе, пришло - "
        + str(response.json()["status"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 'ok'"
    )
    assert response.json()["data"]["email"] == email, (
        "Ошибка в email, пришло - "
        + str(response.json()["data"]["email"])
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - "
        + email
    )

    user_id = response.json()["data"]["id"]

    response = requests.get(
        admin_host + "/api/organizations/access_token/" + user_id,
        {},
        headers=adminAuth(admin_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    user_token = response.json()["access_token"]
    user_Rtoken = response.json()["refresh_token"]
    return [user_token, user_Rtoken]


def test_verifyLegalEntity(iam, host, admin_user, admin_host, frontend_host):  # юрлицо
    tokens = create_user(iam, admin_user, admin_host)
    access_token = tokens[0]
    refresh_token = tokens[1]
    # запрашиваем данные по организации
    response = requests.get(
        host + "/api/payment/v1/verification/info/organization",
        {
            "inn": "0274035703",  # БАШКИРСКАЯ РЕСПУБЛИКАНСКАЯ КОЛЛЕГИЯ АДВОКАТОВ
            "kpp": "027401001",
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    # устанавливаем данные по организации
    response = requests.post(
        host + "/api/payment/v1/verification/organization",
        {},
        {
            "inn": "0274035703",  # БАШКИРСКАЯ РЕСПУБЛИКАНСКАЯ КОЛЛЕГИЯ АДВОКАТОВ"
            "kpp": "027401001",
        },
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    # меняем на другие данные
    response = requests.post(
        host + "/api/payment/v1/verification/organization",
        {},
        {
            "inn": "0208004501",  # ООО "АЛИНА"
            "kpp": "020801001",
        },
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    f = open("text123.txt", "w")
    f.write("old refresh" + refresh_token + "\n")
    f.write("old accept" + access_token + "\n")
    # пробрасываем accept
    response = requests.post(
        host + "/api/payment/v1/verification/accept", {}, {}, headers=auth(access_token)
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 204"
    )

    # f.write(access_token+"/n")
    # пробрасываем refresh_token
    f.write("simple refresh" + refresh_token + "\n")
    response = requests.post(
        iam + "/api/login/oauth/refresh_token",
        {},
        {
            "grant_type": "refresh_token",
            "client_id": "SolarCloud",
            "refresh_token": refresh_token,
        },
        headers={"Origin": frontend_host, "Referrer": frontend_host + "/"},
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    access_token = response.json()["access_token"]
    assert response.json()["refresh_token"] != refresh_token
    decoded_header = jwt.get_unverified_header(access_token)
    decoded_payload = jwt.decode(access_token, options={"verify_signature": False})
    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT'"
    )
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["typ"]
        + "  ожидалось - 'JWT-SolarCloud'"
    )
    assert decoded_payload["isUserTypeAccepted"] == True, (
        "Ошибка в isAdmin токена, пришло - "
        + str(decoded_payload["isAdmin"] + "ожидалось True")
    )
    # пытаемся снова поменять данные (не должно пройти)
    response = requests.post(
        host + "/api/payment/v1/verification/organization",
        {},
        {
            "inn": "0274035703",  # БАШКИРСКАЯ РЕСПУБЛИКАНСКАЯ КОЛЛЕГИЯ АДВОКАТОВ
            "kpp": "027401001",
        },
        headers=auth(access_token),
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 400"
    )


def test_verifyIE(iam, host, admin_user, admin_host):  # ипэшник
    tokens = create_user(iam, admin_user, admin_host)
    access_token = tokens[0]
    refresh_token = tokens[1]
    # запрашиваем данные по организации
    response = requests.get(
        host + "/api/payment/v1/verification/info/organization",
        {
            "inn": "504414850081"  # ИП КАЛЯМИН ВЛАДИСЛАВ ГЕННАДЬЕВИЧ
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    # устанавливаем данные по организации
    response = requests.post(
        host + "/api/payment/v1/verification/organization",
        {},
        {
            "inn": "504414850081"  # ИП КАЛЯМИН ВЛАДИСЛАВ ГЕННАДЬЕВИЧ
        },
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    # меняем на другие данные
    response = requests.post(
        host + "/api/payment/v1/verification/organization",
        {},
        {
            "inn": "504414850081"  # ИП КАЛЯМИН ВЛАДИСЛАВ ГЕННАДЬЕВИЧ
        },
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    # пробрасываем accept
    response = requests.post(
        host + "/api/payment/v1/verification/accept", {}, {}, headers=auth(access_token)
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 204"
    )
    # пробрасываем refresh_token
    response = requests.post(
        iam + "/api/login/oauth/refresh_token",
        {},
        {
            "grant_type": "refresh_token",
            "client_id": "SolarCloud",
            "refresh_token": refresh_token,
        },
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    access_token = response.json()[
        "access_token"
    ]  # пытаемся снова поменять данные (не должно пройти)
    decoded_header = jwt.get_unverified_header(access_token)
    decoded_payload = jwt.decode(access_token, options={"verify_signature": False})
    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT'"
    )
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["typ"]
        + "  ожидалось - 'JWT-SolarCloud'"
    )
    assert decoded_payload["isUserTypeAccepted"] == True, (
        "Ошибка в isAdmin токена, пришло - "
        + str(decoded_payload["isAdmin"] + "ожидалось True")
    )
    response = requests.post(
        host + "/api/payment/v1/verification/organization",
        {},
        {
            "inn": "504414850081"  # ИП КАЛЯМИН ВЛАДИСЛАВ ГЕННАДЬЕВИЧ
        },
        headers=auth(access_token),
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 204"
    )


def test_verifyIndividual(iam, host, admin_user, admin_host):  # физик
    tokens = create_user(iam, admin_user, admin_host)
    access_token = tokens[0]
    refresh_token = tokens[1]
    # добавляем личные данные физика
    response = requests.post(
        host + "/api/payment/v1/verification/user",
        {},
        {"fio": "автоюзер", "birth_date": "2017-12-27"},
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 204"
    )
    # меняем данные физика
    response = requests.post(
        host + "/api/payment/v1/verification/user",
        {},
        {"fio": "автоюзердва", "birth_date": "2016-12-27"},
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 204"
    )
    # пробрасываем accept
    response = requests.post(
        host + "/api/payment/v1/verification/accept", {}, {}, headers=auth(access_token)
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 204"
    )
    # пробрасываем refresh_token
    response = requests.post(
        iam + "/api/login/oauth/refresh_token",
        {},
        {
            "grant_type": "refresh_token",
            "client_id": "SolarCloud",
            "refresh_token": refresh_token,
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    access_token = response.json()["access_token"]
    decoded_header = jwt.get_unverified_header(access_token)
    decoded_payload = jwt.decode(access_token, options={"verify_signature": False})
    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT'"
    )
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["typ"]
        + "  ожидалось - 'JWT-SolarCloud'"
    )
    assert decoded_payload["isUserTypeAccepted"] == True, (
        "Ошибка в isAdmin токена, пришло - "
        + str(decoded_payload["isAdmin"] + "ожидалось True")
    )
    # пытаемся снова поменять данные (не должно пройти)
    response = requests.post(
        host + "/api/payment/v1/verification/user",
        {},
        {"fio": "автоюзер", "birth_date": "2017-12-27"},
        headers=auth(access_token),
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 400"
    )


@pytest.mark.parametrize(
    "tariff,new_tariff_amount",
    [
        ("51de7d76-278f-44d3-8740-7d0a83b4c419", 1800),  # оптимальный с 1мб\с
        ("42879b9d-8c90-425d-99bb-d5ab22a536a2", 7800),  # продвинутый с 1мб\с и 5 rps
        ("7d837a7f-b3d7-4309-9961-a9680e27d7e3", 10200),  # продвинутый с 1мб\с и 10 rps
        ("ee9b4be8-8f42-4f21-9867-01ac95840b9d", 13800),  # продвинутый с 1мб\с и 20 rps
        ("82e6b206-435b-46c0-815d-84803d2f4396", 22200),  # продвинутый с 1мб\с и 50 rps
        ("01aa3fa6-20b3-4bce-9fce-91638f5548fd", 37800),  # продвинутый с 1мб\с и 70 rps
        ("7e1dc76b-922a-4797-adf8-57fb0c90abb5", 61800),
    ],
)  # продвинутый с 1мб\с и 90 rps
def test_calculate(iam, tariff, new_tariff_amount, host, user=TarifUser):
    token = login(iam, user)["access_token"]
    response = requests.get(
        host + "/api/payment/v1/tariff/user/", {}, headers=auth(token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    assert (response.json()["start_date"] in [None, ""]) == False
    assert (response.json()["end_date"] in [None, ""]) == False
    assert response.json()["last_period"] == False
    assert response.json()["is_paused"] == False
    assert response.json()["balance"] == "0.00"
    assert response.json()["tariff"]["price"] == "1200.00"  # цена базового тарифа
    current_tariff_amount = 1200  # цена базового тарифа
    assert response.json()["tariff"]["id"] == "f0051ecc-ad81-4261-af7f-60a2facd2524"
    assert response.json()["tariff"]["services"][0] == {
        "service": "AntiDDoS",
        "service_limit": 1,
        "unit": 0,
    }
    import datetime

    start_date = formatTimeToDay(response.json()["start_date"])
    now_date = formatTimeToDay(datetime.datetime.now())
    response = requests.get(
        host + "/api/payment/v1/tariff/user/calculate/" + str(tariff),
        {},
        headers=auth(token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    a = now_date - start_date
    assert (
        int(float(response.json()["amount"]))
        == (new_tariff_amount - current_tariff_amount) * (30 - a.days) // 30
    )


def test_TRY(iam, host, admin_user, admin_host, frontend_host):  # юрлицо
    tokens = create_user(iam, admin_user, admin_host)
    access_token = tokens[0]
    refresh_token = tokens[1]
    # response = requests.post(iam_host + "/api/login/oauth/access_token",{},
    #  {
    #    "grant_type": "password",
    #    "client_id": "SolarCloud",
    #     "username": "r7p5d6o6p8@qzueos.com",
    #    "password": "ztcMq2/ru5g2WWXVh}8{"
    #  })
    # assert response.status_code == 200, "Ошибка в статус коде, пришло - " +str(response.status_code)+ str(dump.dump_all(response).decode('utf-8')) + "   ожидалось - 200"
    # access_token = response.json()["access_token"]
    # refresh_token = response.json()["refresh_token"]
    # устанавливаем данные по организации
    response = requests.post(
        host + "/api/payment/v1/verification/organization",
        {},
        {
            "inn": "0274035703",  # БАШКИРСКАЯ РЕСПУБЛИКАНСКАЯ КОЛЛЕГИЯ АДВОКАТОВ"
            "kpp": "027401001",
        },
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    # пробрасываем accept
    response = requests.post(
        host + "/api/payment/v1/verification/accept", {}, {}, headers=auth(access_token)
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 204"
    )

    response = requests.post(
        iam + "/api/login/oauth/refresh_token",
        {},
        {
            "grant_type": "refresh_token",
            "client_id": "SolarCloud",
            "refresh_token": refresh_token,
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    access_token = response.json()["access_token"]
    refresh_token = response.json()["refresh_token"]
    decoded_header = jwt.get_unverified_header(access_token)
    decoded_payload = jwt.decode(access_token, options={"verify_signature": False})
    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT'"
    )
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["typ"]
        + "  ожидалось - 'JWT-SolarCloud'"
    )
    assert decoded_payload["isUserTypeAccepted"] == True, (
        "Ошибка в isAdmin токена, пришло - "
        + str(decoded_payload["isAdmin"] + "ожидалось True")
    )
    f = open("text123.txt", "w")
    f.write(str(decoded_payload["isUserTypeAccepted"]))
    f.close()
    response = requests.post(
        host + "/api/payment/v1/verification/organization",
        {},
        {
            "inn": "0208004501",  # ООО "АЛИНА"
            "kpp": "020801001",
        },
        headers=auth(access_token),
    )
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
