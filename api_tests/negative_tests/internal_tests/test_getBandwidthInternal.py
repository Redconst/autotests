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


@pytest.mark.parametrize(
    "uuid,status_code,expected_result,response_place",
    [
        ("", 404, "Not Found", "detail"),
        (
            "sdf",
            400,
            "Input should be a valid UUID, invalid character: expected an optional prefix of `urn:uuid:` followed by [0-9a-fA-F-], found `s` at 1",
            "msg",
        ),
        (
            None,
            400,
            "Input should be a valid UUID, invalid character: expected an optional prefix of `urn:uuid:` followed by [0-9a-fA-F-], found `N` at 1",
            "msg",
        ),
        (
            9999999,
            400,
            "Input should be a valid UUID, invalid length: expected length 32 for simple format, found 7",
            "msg",
        ),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid UUID, invalid length: expected length 32 for simple format, found 82",
            "msg",
        ),
        (
            123.2,
            400,
            "Input should be a valid UUID, invalid character: expected an optional prefix of `urn:uuid:` followed by [0-9a-fA-F-], found `.` at 4",
            "msg",
        ),
        (
            0,
            400,
            "Input should be a valid UUID, invalid length: expected length 32 for simple format, found 1",
            "msg",
        ),
    ],
)
def test_GetBandwidthNegativeuuid(
    host, uuid, status_code, expected_result, response_place
):
    internal = Internal(host, user_uuid=uuid)
    response = internal.PostGetBandwidth(
        body={
            "domain_ids": [stable_dom_id],
            "date_start": "2024-12-03T14:21:37.746Z",
            "date_end": "2025-01-03T14:21:37.746Z",
            "step": 1,
        }
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "domain_ids,status_code,expected_result,response_place",
    [
        ("", 400, "Input should be a valid list", "msg"),
        ("sdf", 400, "Input should be a valid list", "msg"),
        (None, 400, "Input should be a valid list", "msg"),
        (9999999, 400, "Input should be a valid list", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid list",
            "msg",
        ),
        (123.2, 400, "Input should be a valid list", "msg"),
        (0, 400, "Input should be a valid list", "msg"),
        (
            [""],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            ["sdf"],
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        ([None], 400, "Input should be a valid integer", "msg"),
        pytest.param(
            [9999999],
            400,
            "Input should be a valid integer",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Undefined error occurred.",
            "detail",
        ),
        (
            [123.2],
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        pytest.param(
            [0],
            400,
            "Input should be a valid datetime",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200
    ],
)
def test_GetBandwidthNegativedomain_ids(
    host, domain_ids, status_code, expected_result, response_place
):
    internal = Internal(host, user_uuid="3fa85f64-5717-4562-b3fc-2c963f66afa6")
    response = internal.PostGetBandwidth(
        body={
            "domain_ids": domain_ids,
            "date_start": "2024-12-03T14:21:37.746Z",
            "date_end": "2025-01-03T14:21:37.746Z",
            "step": 1,
        }
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "date_start,status_code,expected_result,response_place",
    [
        (
            "",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            "sdf",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (None, 400, "Input should be a valid datetime", "msg"),
        pytest.param(
            9999999,
            400,
            "date_start can't be bigger then date_end",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200 ??????????????/
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid datetime, dates after 9999 are not supported as unix timestamps",
            "msg",
        ),
        pytest.param(
            123.2,
            400,
            "date_start can't be bigger then date_end",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200 ??????????????/
        pytest.param(
            0,
            400,
            "date_start can't be bigger then date_end",
            "msg",
            marks=pytest.mark.xfail(reason="expected to fail"),
        ),  # 200 ??????????????/
        ([""], 400, "Input should be a valid datetime", "msg"),
        (["sdf"], 400, "Input should be a valid datetime", "msg"),
        ([None], 400, "Input should be a valid datetime", "msg"),
        ([9999999], 400, "Input should be a valid datetime", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be a valid datetime",
            "msg",
        ),
        ([123.2], 400, "Input should be a valid datetime", "msg"),
        ([0], 400, "Input should be a valid datetime", "msg"),
    ],
)
def test_GetBandwidthNegativedate_start(
    host, date_start, status_code, expected_result, response_place
):
    internal = Internal(host, user_uuid="3fa85f64-5717-4562-b3fc-2c963f66afa6")
    response = internal.PostGetBandwidth(
        body={
            "domain_ids": [stable_dom_id],
            "date_start": date_start,
            "date_end": "2025-01-03T14:21:37.746Z",
            "step": 1,
        }
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "date_end,status_code,expected_result,response_place",
    [
        (
            "",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (
            "sdf",
            400,
            "Input should be a valid datetime or date, input is too short",
            "msg",
        ),
        (None, 400, "Input should be a valid datetime", "msg"),
        (9999999, 400, "date_start can't be bigger then date_end", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be a valid datetime, dates after 9999 are not supported as unix timestamps",
            "msg",
        ),
        (123.2, 400, "date_start can't be bigger then date_end", "msg"),
        (0, 400, "date_start can't be bigger then date_end", "msg"),
        ([""], 400, "Input should be a valid datetime", "msg"),
        (["sdf"], 400, "Input should be a valid datetime", "msg"),
        ([None], 400, "Input should be a valid datetime", "msg"),
        ([9999999], 400, "Input should be a valid datetime", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be a valid datetime",
            "msg",
        ),
        ([123.2], 400, "Input should be a valid datetime", "msg"),
        ([0], 400, "Input should be a valid datetime", "msg"),
    ],
)
def test_GetBandwidthNegativedate_end(
    host, date_end, status_code, expected_result, response_place
):
    internal = Internal(host, user_uuid="3fa85f64-5717-4562-b3fc-2c963f66afa6")
    response = internal.PostGetBandwidth(
        body={
            "domain_ids": [stable_dom_id],
            "date_start": "2025-01-03T14:21:37.746Z",
            "date_end": date_end,
            "step": 1,
        }
    )
    assert response.status_code == status_code, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(status_code)
    )

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


@pytest.mark.parametrize(
    "step,status_code,expected_result,response_place",
    [
        (
            "",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (
            "sdf",
            400,
            "Input should be a valid integer, unable to parse string as an integer",
            "msg",
        ),
        (None, 400, "Input should be a valid integer", "msg"),
        (9999999, 400, "Input should be less than or equal to 4320", "msg"),
        (
            9999999999999999999999999999999999999999999999999999999999999999999999999999999999,
            400,
            "Input should be less than or equal to 4320",
            "msg",
        ),
        (
            123.2,
            400,
            "Input should be a valid integer, got a number with a fractional part",
            "msg",
        ),
        (0, 400, "Input should be greater than 0", "msg"),
        ([""], 400, "Input should be a valid integer", "msg"),
        (["sdf"], 400, "Input should be a valid integer", "msg"),
        ([None], 400, "Input should be a valid integer", "msg"),
        ([9999999], 400, "Input should be a valid integer", "msg"),
        (
            [
                9999999999999999999999999999999999999999999999999999999999999999999999999999999999
            ],
            400,
            "Input should be a valid integer",
            "msg",
        ),
        ([123.2], 400, "Input should be a valid integer", "msg"),
        ([0], 400, "Input should be a valid integer", "msg"),
    ],
)
def test_GetBandwidthNegativestep(
    host, step, status_code, expected_result, response_place
):
    internal = Internal(host, user_uuid="3fa85f64-5717-4562-b3fc-2c963f66afa6")
    response = internal.PostGetBandwidth(
        body={
            "domain_ids": [stable_dom_id],
            "date_start": "2025-01-03T14:21:37.746Z",
            "date_end": "2025-01-03T14:21:37.746Z",
            "step": step,
        }
    )
    assert response.status_code == status_code

    if status_code == 400:
        # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода
        if response_place == "detail":
            assert response.json()["detail"] == expected_result
        elif response_place == "msg":
            assert response.json()["detail"][0]["msg"] == expected_result


def test_GetBandwidthPositive(host):
    body = {
        "domain_ids": [stable_dom_id],
        "date_start": "2025-04-01T11:03:02.319Z",
        "date_end": "2025-04-01T11:03:02.319Z",
        "step": 1000,
    }

    internal = Internal(host, user_uuid="3fa85f64-5717-4562-b3fc-2c963f66afa6")
    response = internal.PostGetBandwidth(body=body)
    assert response.status_code == 400, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(400)
    )
    assert response.json()["detail"][0]["msg"] == "step can't be bigger then date range"

    body = {**body, **{"date_start": "2025-01-01T11:03:02.319Z"}}

    response = internal.PostGetBandwidth(body=body)
    assert response.status_code == 200
    assert response.json() == {
        "domain_ids": [],  # ?????
        "date_start": "2025-01-01T11:03:02.319000",
        "date_end": "2025-04-01T11:03:02.319000",
        "step": 1,
        "count": 0,
        "dirty_in_traffic": {"traffic": [], "min": 0, "avg": 0, "max": 0},
        "filter_in_traffic": {"traffic": [], "min": 0, "avg": 0, "max": 0},
        "out_traffic": {"traffic": [], "min": 0, "avg": 0, "max": 0},
        "ptl95": 0,
    }
