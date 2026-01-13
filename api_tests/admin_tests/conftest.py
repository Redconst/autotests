import requests
import pytest
from requests_toolbelt.utils import dump
from api_autotest.api_tests.negative_tests.constants import USER as User
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from api_autotest.api_tests.admin_tests.api_requests.payment import Payment
from api_autotest.api_tests.admin_tests.api_requests.iam import Iam
from dotenv import load_dotenv
import os
import random


@pytest.fixture(scope="session")
def admin_token(iam=os.getenv("iam_url")):
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": os.getenv("admin_user_login"),
            "password": os.getenv("admin_user_password"),
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    return response.json()


# returns user_uuid from user email, starts with "oleinikovkonstantine+automation".
# if user does not exist, creates user
# if user has tariff, deletes it and creates a new one


@pytest.fixture(scope="session")
def create_user(admin_host, admin_token):
    iam = Iam(admin_host, access_token=admin_token["access_token"])
    response = iam.GetUsers(params={"limit": 10000})
    r = response.json()
    try:
        for i in range((r["total_count"]) - 1):
            if "oleinikovkonstantine+automation" in r["data"][i]["email"]:
                user_uuid = r["items"][i]["id"]
                break
            else:
                continue

    except Exception as e:
        user_uuid = None
        print(f"error: {e}")

    if user_uuid != None:
        payment = Payment(
            admin_host, access_token=admin_token["access_token"], user_uuid=user_uuid
        )
        response = payment.GetBillingInfo()
        if response.json() != {}:
            iam = Iam(
                admin_host,
                access_token=admin_token["access_token"],
                user_uuid=user_uuid,
            )
            response = iam.DeleteUser()
            user_uuid = None

    if user_uuid == None:
        global email
        email = f"oleinikovkonstantine+automation{random.randint(0, 10000)}@yandex.ru"

        response = iam.PostCreateUser(body={"email": email})

        user_id = response.json()["data"]["id"]
    return user_id


@pytest.fixture(scope="session")
def getTariffs(admin_host, admin_token):
    iam = Iam(admin_host, access_token=admin_token["access_token"])
    response = iam.GetUsers(params={"limit": 10000})
    r = response.json()
    try:
        for i in range((r["total_count"]) - 1):
            if "oleinikovkonstantine+automation" in r["data"][i]["email"]:
                user_uuid = r["items"][i]["id"]
                break
            else:
                continue

    except Exception as e:
        user_uuid = None
        print(f"error: {e}")

    if user_uuid != None:
        payment = Payment(
            admin_host, access_token=admin_token["access_token"], user_uuid=user_uuid
        )
        response = payment.GetBillingInfo()
        if response.json() != {}:
            iam = Iam(
                admin_host,
                access_token=admin_token["access_token"],
                user_uuid=user_uuid,
            )
            response = iam.DeleteUser()
            user_uuid = None

    if user_uuid == None:
        global email
        email = f"oleinikovkonstantine+automation{random.randint(0, 10000)}@yandex.ru"

        response = iam.PostCreateUser(body={"email": email})

        user_id = response.json()["data"]["id"]
    return user_id
