import requests
import pytest
from requests_toolbelt.utils import dump
import requests
from negative_tests.constants import COMMON_USER as common_user
from negative_tests.api_requests.resource import Resource
from negative_tests.api_requests.web_protection import (
    WebProtection,
)
from negative_tests.api_requests.usefull_methods import (
    Usefull_methods,
)
from negative_tests.api_requests.internal import Internal
from negative_tests.constants import (
    STABLE_RES_ID as stable_res_id,
)
from negative_tests.constants import (
    STABLE_DOM_ID as stable_dom_id,
)


def test_ForceRevalidate(host):
    internal = Internal(host, user_uuid="6bc1b0b0-4377-45ca-976e-434c77ee8f6e")
    response = internal.PostForceRevalidate()
    assert response.status_code == 201

    response = internal.PostForceRevalidateRes()
    assert response.status_code == 201
