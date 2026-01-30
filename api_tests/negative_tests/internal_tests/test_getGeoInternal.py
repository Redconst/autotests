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
def test_GetGeoNegativeuuid(host, uuid, status_code, expected_result, response_place):
    internal = Internal(host, user_uuid=uuid)
    response = internal.PostGetGeo(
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
def test_GetGeoNegativedomain_ids(
    host, domain_ids, status_code, expected_result, response_place
):
    internal = Internal(host, user_uuid="3fa85f64-5717-4562-b3fc-2c963f66afa6")
    response = internal.PostGetGeo(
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
            "Input should be a valid list",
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
def test_GetGeoNegativedate_start(
    host, date_start, status_code, expected_result, response_place
):
    internal = Internal(host, user_uuid="3fa85f64-5717-4562-b3fc-2c963f66afa6")
    response = internal.PostGetGeo(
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
def test_GetGeoNegativedate_end(
    host, date_end, status_code, expected_result, response_place
):
    internal = Internal(host, user_uuid="3fa85f64-5717-4562-b3fc-2c963f66afa6")
    response = internal.PostGetGeo(
        body={
            "domain_ids": [stable_dom_id],
            "date_start": "2025-01-03T14:21:37.746Z",
            "date_end": date_end,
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
def test_GetGeoNegativestep(host, step, status_code, expected_result, response_place):
    internal = Internal(host, user_uuid="3fa85f64-5717-4562-b3fc-2c963f66afa6")
    response = internal.PostGetGeo(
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


def test_GetGeoPositive(host):
    internal = Internal(host, user_uuid="6bc1b0b0-4377-45ca-976e-434c77ee8f6e")
    response = internal.PostGetGeo(
        body={
            "domain_ids": [stable_dom_id],
            "date_start": "2025-01-01T11:03:02.319Z",
            "date_end": "2025-04-01T11:03:02.319Z",
            "step": 1,
        }
    )
    assert response.status_code == 200
    assert response.json() == {
        "domain_ids": [stable_dom_id],
        "date_start": "2025-01-01T11:03:02.319000",
        "date_end": "2025-04-01T11:03:02.319000",
        "geo_requests": {
            "AF": 0,
            "AL": 0,
            "DZ": 0,
            "AD": 0,
            "AO": 0,
            "AG": 0,
            "AR": 0,
            "AM": 0,
            "AU": 0,
            "AT": 0,
            "AZ": 0,
            "BS": 0,
            "BH": 0,
            "BD": 0,
            "BB": 0,
            "BY": 0,
            "BE": 0,
            "BZ": 0,
            "BJ": 0,
            "BT": 0,
            "BO": 0,
            "BA": 0,
            "BW": 0,
            "BR": 0,
            "BN": 0,
            "BG": 0,
            "BF": 0,
            "BI": 0,
            "KH": 0,
            "CM": 0,
            "CA": 0,
            "CV": 0,
            "CF": 0,
            "TD": 0,
            "CL": 0,
            "CN": 0,
            "CO": 0,
            "KM": 0,
            "CG": 0,
            "CD": 0,
            "CR": 0,
            "CI": 0,
            "HR": 0,
            "CU": 0,
            "CY": 0,
            "CZ": 0,
            "DK": 0,
            "DJ": 0,
            "DM": 0,
            "DO": 0,
            "EC": 0,
            "EG": 0,
            "SV": 0,
            "GQ": 0,
            "ER": 0,
            "EE": 0,
            "ET": 0,
            "FJ": 0,
            "FI": 0,
            "FR": 0,
            "GA": 0,
            "GM": 0,
            "GE": 0,
            "DE": 0,
            "GH": 0,
            "GR": 0,
            "GD": 0,
            "GT": 0,
            "GN": 0,
            "GW": 0,
            "GY": 0,
            "HT": 0,
            "HN": 0,
            "HU": 0,
            "IS": 0,
            "IN": 0,
            "ID": 0,
            "IR": 0,
            "IQ": 0,
            "IE": 0,
            "IL": 0,
            "IT": 0,
            "JM": 0,
            "JP": 0,
            "JO": 0,
            "KZ": 0,
            "KE": 0,
            "KI": 0,
            "KP": 0,
            "KR": 0,
            "KW": 0,
            "KG": 0,
            "LA": 0,
            "LV": 0,
            "LB": 0,
            "LS": 0,
            "LR": 0,
            "LY": 0,
            "LI": 0,
            "LT": 0,
            "LU": 0,
            "MK": 0,
            "MG": 0,
            "MW": 0,
            "MY": 0,
            "MV": 0,
            "ML": 0,
            "MT": 0,
            "MH": 0,
            "MR": 0,
            "MU": 0,
            "MX": 0,
            "FM": 0,
            "MA": 0,
            "MD": 0,
            "MC": 0,
            "MN": 0,
            "ME": 0,
            "MZ": 0,
            "MM": 0,
            "NA": 0,
            "NR": 0,
            "NP": 0,
            "NL": 0,
            "NZ": 0,
            "NI": 0,
            "NE": 0,
            "NG": 0,
            "NO": 0,
            "OM": 0,
            "PK": 0,
            "PW": 0,
            "PA": 0,
            "PG": 0,
            "PY": 0,
            "PE": 0,
            "PH": 0,
            "PL": 0,
            "PT": 0,
            "QA": 0,
            "RO": 0,
            "RU": 0,
            "RW": 0,
            "KN": 0,
            "LC": 0,
            "VC": 0,
            "WS": 0,
            "SM": 0,
            "ST": 0,
            "SA": 0,
            "SN": 0,
            "RS": 0,
            "SC": 0,
            "SL": 0,
            "SG": 0,
            "SK": 0,
            "SI": 0,
            "SB": 0,
            "SO": 0,
            "ZA": 0,
            "SS": 0,
            "ES": 0,
            "LK": 0,
            "SD": 0,
            "SR": 0,
            "SZ": 0,
            "SE": 0,
            "CH": 0,
            "SY": 0,
            "TJ": 0,
            "TZ": 0,
            "TH": 0,
            "TL": 0,
            "TG": 0,
            "TO": 0,
            "TT": 0,
            "TN": 0,
            "TR": 0,
            "TM": 0,
            "TV": 0,
            "UG": 0,
            "UA": 0,
            "AE": 0,
            "GB": 0,
            "US": 0,
            "UY": 0,
            "UZ": 0,
            "VU": 0,
            "VE": 0,
            "VN": 0,
            "YE": 0,
            "ZM": 0,
            "ZW": 0,
        },
    }
