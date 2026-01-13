import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from api_autotest.api_tests.negative_tests.constants import COMMON_USER as common_user
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from api_autotest.api_tests.negative_tests.api_requests.web_protection import (
    WebProtection,
)
from api_autotest.api_tests.negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)
from api_autotest.api_tests.negative_tests.api_requests.internal import Internal
from api_autotest.api_tests.negative_tests.constants import (
    STABLE_RES_ID as stable_res_id,
)
from api_autotest.api_tests.negative_tests.constants import (
    STABLE_DOM_ID as stable_dom_id,
)


def test_UserTariff(host):
    internal = Internal(host, user_uuid="6bc1b0b0-4377-45ca-976e-434c77ee8f6e")
    response = internal.GetUserTariff()
    assert response.status_code == 200
    assert response.json() == {
        "start_date": "2025-03-03T12:03:30.070000Z",
        "end_date": "2025-04-02T12:03:43.239000Z",
        "last_period": False,
        "is_paused": False,
        "tariff": {
            "name": "Стартовый тариф",
            "part_number": "SS-AAW-ST-1048576M-1000000000000RPS",
            "price": "0.00",
            "client_type": "individual",
            "type": "standart",
            "is_archived": True,
            "services": [
                {"service": "WAF", "service_limit": 1000000000000, "unit": 1},
                {"service": "BotShield", "service_limit": 1048576, "unit": 0},
                {"service": "AntiDDoS", "service_limit": 1048576, "unit": 0},
            ],
            "id": "a9fb8bd1-f874-44b5-8d9a-955f928cc9c9",
        },
        "next_tariff": None,
        "id": "e7f0b020-06b2-41c9-8a4c-8dcad8c4e5ed",
    }
