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


def test_ForceRevalidate(host):
    internal = Internal(host, user_uuid="6bc1b0b0-4377-45ca-976e-434c77ee8f6e")
    response = internal.PostForceRevalidate()
    assert response.status_code == 201

    response = internal.PostForceRevalidateRes()
    assert response.status_code == 201
