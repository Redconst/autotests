import requests
import pytest
from requests_toolbelt.utils import dump
from api_autotest.api_tests.negative_tests.constants import USER as User
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from api_autotest.api_tests.admin_tests.api_requests.payment import Payment
from dotenv import load_dotenv
import time
import datetime
import os
import random


def formatTimeToSeconds(time):
    return datetime.datetime.strftime(
        datetime.datetime.fromisoformat(str(time)), "%Y-%m-%d %H:%M:%S"
    )


@pytest.mark.parametrize("name", ["autotest_tariff"])
@pytest.mark.parametrize("part_number", ["test_part_number"])
@pytest.mark.parametrize("price", [0, 1, 100])
@pytest.mark.parametrize(
    "client_type", ["individual", "legal_entity", "individual_entrepreneur"]
)
@pytest.mark.parametrize("type", ["standart", "expert"])
@pytest.mark.parametrize("plan_type", ["standart", "demo", "free"])
@pytest.mark.parametrize("subscription_type", ["manager", "self"])
@pytest.mark.parametrize("is_archived", [True, False])
@pytest.mark.parametrize(
    "organization_id",
    ["3b81f9b6-802a-4dc8-8589-02d474cd6c57", "3fa85f64-5717-4562-b3fc-2c963f66afa6"],
)
@pytest.mark.parametrize(
    "available_from", [formatTimeToSeconds(datetime.datetime.now())]
)
@pytest.mark.parametrize(
    "available_until",
    [formatTimeToSeconds(datetime.datetime.now() + datetime.timedelta(days=30))],
)
@pytest.mark.parametrize(
    "services",
    [
        [{"service": "AntiDDoS", "service_limit": 10}],
        [
            {"service": "AntiDDoS", "service_limit": 10},
            {"service": "BotShield", "service_limit": 10},
        ],
        [
            {"service": "AntiDDoS", "service_limit": 10},
            {"service": "BotShield", "service_limit": 10},
            {
                "service": "WAF",
                "service_limit": 10,
            },
        ],
    ],
)
def test_updateTariffPositive(
    admin_host,
    admin_token,
    admin_user_uuid,
    name,
    part_number,
    subscription_type,
    type,
    price,
    organization_id,
    client_type,
    plan_type,
    is_archived,
    services,
    available_until,
    available_from,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )

    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(
        body={
            "name": name,
            "part_number": part_number,
            "price": price,
            "client_type": client_type,
            "type": type,
            "plan_type": plan_type,
            "services": services,
            "available_from": available_from,
            "available_until": available_until,
            "subscription_type": subscription_type,
            "is_archived": is_archived,
            "organization_id": organization_id,
        }
    )

    assert response.status_code == 200

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "name,status_code,expected_result,response_place",
    [
        (1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffNegativeName(
    admin_host,
    admin_token,
    admin_user_uuid,
    name,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"name": name})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "part_number,status_code,expected_result,response_place",
    [
        (1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositivePart_number(
    admin_host,
    admin_token,
    admin_user_uuid,
    part_number,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"part_number": part_number})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "price,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (100.1, 400, "", "msg"),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositivePrice(
    admin_host,
    admin_token,
    admin_user_uuid,
    price,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"price": price})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "client_type,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositiveClient_type(
    admin_host,
    admin_token,
    admin_user_uuid,
    client_type,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"client_type": client_type})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "type,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositiveType(
    admin_host,
    admin_token,
    admin_user_uuid,
    type,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"type": type})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "plan_type,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositivePlan_type(
    admin_host,
    admin_token,
    admin_user_uuid,
    plan_type,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"plan_type": plan_type})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "available_from,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositiveAvailable_from(
    admin_host,
    admin_token,
    admin_user_uuid,
    available_from,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"available_from": available_from})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "available_until,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositiveAvailable_until(
    admin_host,
    admin_token,
    admin_user_uuid,
    available_until,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"available_until": available_until})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "subscription_type,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositiveSubscription_type(
    admin_host,
    admin_token,
    admin_user_uuid,
    subscription_type,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"subscription_type": subscription_type})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "is_archived,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositiveIs_archived(
    admin_host,
    admin_token,
    admin_user_uuid,
    is_archived,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"is_archived": is_archived})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "organization_id,status_code,expected_result,response_place",
    [
        (-1, 400, "", "msg"),
        (0.1, 400, "", "msg"),
        (
            "111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111",
            400,
            "",
            "msg",
        ),
        (1, 400, "", "msg"),
        (100.1, 400, "", "msg"),
        (None, 400, "", "msg"),
        (12.2, 400, "", "msg"),
    ],
)
def test_updateTariffPositiveOrganization_id(
    admin_host,
    admin_token,
    admin_user_uuid,
    organization_id,
    status_code,
    expected_result,
    response_place,
):
    payment = Payment(
        admin_host, access_token=admin_token["access_token"], user_uuid=admin_user_uuid
    )
    response = payment.PostCreateTariff(
        body={
            "name": "test_name",
            "part_number": "test_part_number",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standart",
            "services": [{"service": "AntiDDoS", "service_limit": 10}],
            "available_from": formatTimeToSeconds(datetime.datetime.now()),
            "available_until": formatTimeToSeconds(
                datetime.datetime.now() + datetime.timedelta(days=30)
            ),
            "subscription_type": "manager",
            "is_archived": False,
            "organization_id": "3b81f9b6-802a-4dc8-8589-02d474cd6c57",
        }
    )
    assert response.status_code == 200
    tariff_id = response.json()["id"]

    payment = Payment(
        admin_host,
        access_token=admin_token["access_token"],
        user_uuid=admin_user_uuid,
        tariff_id=tariff_id,
    )
    response = payment.PutUpdateTariff(body={"organization_id": organization_id})

    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result

    response = payment.DeleteTariff()

    assert response.status_code == 204


@pytest.mark.parametrize(
    "token,status_code,expected_result",
    [
        ("dfssdf", 401, "Incorrect token."),  # не токен
        ("", 401, "Unauthenticated"),  # пустой токен
        (
            "eyJhbGciOiJSUzI1NiIsImtpZCI6IkpXVC1Tb2xhckNsb3VkIiwidHlwIjoiSldUIn0.eyJhZHZhbmNlZCI6dHJ1ZSwiYXVkIjpbIlNvbGFyQ2xvdWQiXSwiZW1haWwiOiJ0ZXN0LXVzZXJAZXhhbXBsZS5jb20iLCJleHAiOjE3NTU1ODk3NDEsImZpcnN0TmFtZSI6IiIsImhhc0ZyZWVUYXJpZmYiOmZhbHNlLCJpYXQiOjE3NTU1ODg4NDEsImlkIjoiODNlZjU1N2ItMjdjOS00MDQ5LTg1NTgtOTViMWQwZGYxNzBmIiwiaXNBZG1pbiI6ZmFsc2UsImlzRGVsZXRlZCI6ZmFsc2UsImlzR2xvYmFsQWRtaW4iOmZhbHNlLCJpc01haW5Pcmdhbml6YXRpb24iOnRydWUsImlzVXNlclR5cGVBY2NlcHRlZCI6dHJ1ZSwiaXNzIjoiaHR0cHM6Ly9pYW0ucC5ydHNsLm9ubCIsImp0aSI6ImFkbWluLzA5YjVhNDNmLTRiZjAtNGVlZi05MWFkLWFjMTA5YjgyZDI2YSIsImxhc3ROYW1lIjoiIiwibmJmIjoxNzU1NTg4ODQxLCJub25jZSI6IiIsIm9yZ2FuaXphdGlvbklkIjoiM2I4MWY5YjYtODAyYS00ZGM4LTg1ODktMDJkNDc0Y2Q2YzU3Iiwic2NvcGUiOiIiLCJzZXJ2aWNlcyI6eyJBbnRpRERvUyI6eyJpc0Rpc2FibGVkIjpmYWxzZX0sIkJvdFNoaWVsZCI6eyJpc0Rpc2FibGVkIjpmYWxzZX0sIldBRiI6eyJpc0Rpc2FibGVkIjpmYWxzZX19LCJzdWIiOiI4M2VmNTU3Yi0yN2M5LTQwNDktODU1OC05NWIxZDBkZjE3MGYiLCJ0YWciOiIiLCJ0b2tlblR5cGUiOiJhY2Nlc3MtdG9rZW4iLCJ1c2VyVHlwZSI6ImluZGl2aWR1YWwifQ.oVPbe30bPoP5JL3eeEFsFy6iNc4cF7786t7oyX7iOmK4gtp7UOJbOjK-oUL0mLrx1CEPLkmmJpYGRLZ0UJVVNeWQdEhhiLMKZ-NhOBr4aHpxKzByjFaAMm0X-btuO_kAnTA8tfbRO1DnPvjtzUipHI7Tt8XYl-EGHjU8hUOr0JA1tnPhNeX7PDePtILb71eGECc4iCqjitE94Dzcto5XplHist3__EUq1Tp8AJzUANtAfZgRK9E_8t6ZrXXjdGcp1nVU5pS3HcuWsVJfGiyN3TmUOwMM8CA_42EQE3zO7drCNCWLvipXIFP_2sLOt59fuz06r1ZBuKlBAnnqrKCo7g",
            401,
            "Token expired.",
        ),  # протухший токен
        (
            "eyJhbGciOiJSUzI1NiIsImtpZCI6IkpXVC1Tb2xhckNsb3VkIiwidHlwIjoiSldUIn0.eyJhZHZhbmNlZCI6dHJ1ZSwiYXVkIjpbIlNvbGFyQ2xvdWQiXSwiZW1haWwiOiJhZG1pbkBleGFtcGxlLmNvbSIsImV4cCI6MTc1NTU5MTY0NiwiZmlyc3ROYW1lIjoiIiwiaGFzRnJlZVRhcmlmZiI6ZmFsc2UsImlhdCI6MTc1NTU5MDc0NiwiaWQiOiJhZWM5YzI2Yi1jOTc0LTRmZDItOGJjYi1mMThmMDIyYjRmOTIiLCJpc0FkbWluIjp0cnVlLCJpc0RlbGV0ZWQiOmZhbHNlLCJpc0dsb2JhbEFkbWluIjp0cnVlLCJpc01haW5Pcmdhbml6YXRpb24iOnRydWUsImlzVXNlclR5cGVBY2NlcHRlZCI6ZmFsc2UsImlzcyI6Imh0dHBzOi8vaWFtLnAucnRzbC5vbmwiLCJqdGkiOiJhZG1pbi9iYTdiNjE3OS02N2QyLTQ0YzQtOGQxNy1jNTBhYTRjOWVmZDgiLCJsYXN0TmFtZSI6IiIsIm5iZiI6MTc1NTU5MDc0Niwibm9uY2UiOiIiLCJvcmdhbml6YXRpb25JZCI6IjNiODFmOWI2LTgwMmEtNGRjOC04NTg5LTAyZDQ3NGNkNmM1NyIsInNjb3BlIjoiIiwic2VydmljZXMiOnt9LCJzdWIiOiJhZWM5YzI2Yi1jOTc0LTRmZDItOGJjYi1mMThmMDIyYjRmOTIiLCJ0YWciOiJzdGFmZiIsInRva2VuVHlwZSI6ImFjY2Vzcy10b2tlbiIsInVzZXJUeXBlIjoiIn0.S02P-FInD1DgZZmStNuDEZHQLJMK9U-P2MQqiH2dC0rhLJ9I4Eo6ChR6NjgH-ILnsF4NtbKVRqgHnZs_EGJubPKINXV_pnrAZY-S9xAplEMe1YNPoxsyXGPdcSG2fcu6qfudAULF0lxzZE2WcnQLk3LIqSf-uZ6phX9HIPfsXlgrTHbzNieNX9LQeccoQRieHuDzttUACuZm45gj6E3-nap6z39ixnZktIF52S2D8izV2PaIyNBgON-dtSuCDBQNtckbHLRndaOvSDot9wX-16puXepHaTnP_9gJWfT_6NGpZfBcL_E908-wAHasLWVyvVvaC-we8UI1FyMClKKnnQ",
            401,
            "Token expired.",
        ),  # админский протухший токен
    ],
)
def test_updateTariffNegativeWithTokens(
    admin_host, token, admin_user_uuid, status_code, expected_result
):
    payment = Payment(
        admin_host, access_token=token, user_uuid=admin_user_uuid, tariff_id=""
    )

    response = payment.PutUpdateTariff(
        body={
            "name": "string",
            "part_number": "string",
            "price": 0,
            "client_type": "individual",
            "type": "standart",
            "plan_type": "standard",
            "services": [{"service": "AntiDDoS", "service_limit": 0}],
            "available_from": "2025-09-02T07:17:42.041Z",
            "available_until": "2025-09-02T07:17:42.041Z",
            "subscription_type": "self",
            "is_archived": False,
            "organization_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
        }
    )
    assert response.status_code == status_code
    assert response.json()["detail"] == expected_result
