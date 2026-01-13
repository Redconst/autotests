import requests
import allure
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


global access_token
access_token = "eyJhbGciOiJSUzI1NiIsImtpZCI6IkpXVC1Tb2xhckNsb3VkIiwidHlwIjoiSldUIn0.eyJhdWQiOlsiU29sYXJDbG91ZCJdLCJlbWFpbCI6InRlc3QtdXNlckBleGFtcGxlLmNvbSIsImV4cCI6MTcyODMwNjUxNSwiZmlyc3ROYW1lIjoiIiwiaWF0IjoxNzI4MzA1NjE1LCJpZCI6IjZiYzFiMGIwLTQzNzctNDVjYS05NzZlLTQzNGM3N2VlOGY2ZSIsImlzQWRtaW4iOmZhbHNlLCJpc0RlbGV0ZWQiOmZhbHNlLCJpc3MiOiJodHRwczovL2lhbS5wLnJ0c2wub25sIiwianRpIjoiYWRtaW4vNmI2MjA2MjktMzI2YS00OWQyLTkxYWUtNDczZGVkNGU5NTM5IiwibGFzdE5hbWUiOiIiLCJuYmYiOjE3MjgzMDU2MTUsIm5vbmNlIjoiIiwic2NvcGUiOiIiLCJzZXJ2aWNlcyI6eyJBbnRpRERvUyI6eyJpc0Rpc2FibGVkIjpmYWxzZX0sIkJvdFNoaWVsZCI6eyJpc0Rpc2FibGVkIjpmYWxzZX0sIldBRiI6eyJpc0Rpc2FibGVkIjpmYWxzZX19LCJzdWIiOiI2YmMxYjBiMC00Mzc3LTQ1Y2EtOTc2ZS00MzRjNzdlZThmNmUiLCJ0YWciOiIiLCJ0b2tlblR5cGUiOiJhY2Nlc3MtdG9rZW4ifQ.AhDYmzyeOj13I5EzAEm1_8Yw9YGJ9ziqU_KjFAxwUoOPlrtQY7GHhUkRgXgQWk_WaPPxAuK6ywhryOnTOPNw9aO_fOLAec7tQYat1XQk1B73gWWJE9l843omfkPxK0sK4R5bzU6Fh1-P_uIgatoGKmSEDMUWl2E9uelEhT6AfsaCtnNt-flqsTxFQQdZUyAfTFW_QNwQ36fwCS6Xrv35-JA0w0V0iyySkMp9Fgmy5GFWGdcDPPdeUveJ4Jwy_SgXCEas17bA81S4U3ckKzHpV9vIuFcTzw30xdbK0-82wkeuLkhDrN7lDxpBrZC2d8Gn6lULab0MxBpfXTs62Dqo3g"
global refresh_token
global dns_txt_verify_token
global dns_a_security
global domain_id
global resource_id
global origin_ip
global origin_ip_id
global mirror_id
global domain_extention_id
global domain_extention_date
global mirror_extention_id
global mirror_extention_date
global f
f = open("text.txt", "w")


def final_report():
    f.write("тесты завершены!!!" + " \n" + "\n")
    f.write("Данные по ресурсу:" + " \n")
    f.write("access_token" + str(access_token) + " \n" + "\n")
    # f.write("refresh_token" + refresh_token + ' \n'+ '\n')
    f.write("dns_txt_verify_token" + str(dns_txt_verify_token) + " \n" + "\n")
    f.write("dns_a_security" + str(dns_a_security) + " \n" + "\n")
    f.write("domain_id" + str(domain_id) + " \n" + "\n")
    f.write("resource_id" + str(resource_id) + " \n" + "\n")
    f.write("origin_ip" + origin_ip + " \n" + "\n")
    f.write("origin_ip_id" + str(origin_ip_id) + " \n" + "\n")
    f.write("domain_extention_id" + str(domain_extention_id) + " \n" + "\n")
    f.write("domain_extention_date" + domain_extention_date + " \n" + "\n")
    f.write("mirror_extention_id" + str(mirror_extention_id) + " \n" + "\n")
    f.write("mirror_extention_date" + mirror_extention_date + " \n" + "\n")
    f.close


def getdomain(getdomain):
    return getdomain


def getmirror(getmirror):
    return getmirror


def auth(bearer_token):
    return {"Authorization": f"Bearer {bearer_token}", "Cache-Control": "no-store"}


def findAndDeleteExistResource(host, domen):
    response = requests.get(host + "/api/resource/v1/", {}, headers=auth(access_token))
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    resource_count = response.json()["total_count"]
    anb = False
    try:
        for i in range(int(resource_count)):
            assert len(response.json()["items"][i]["domains"]) != 0
            for j in range(len(response.json()["items"][i]["domains"])):
                anb += response.json()["items"][i]["domains"][j]["url"] == domen
            if anb == True:
                local_resource_id = response.json()["items"][i]["id"]
                break
        if anb == True:
            response = requests.delete(
                host + "/api/resource/v1/" + str(local_resource_id),
                headers=auth(access_token),
            )
            assert response.status_code == 204, (
                "Ошибка в статус коде, пришло - "
                + str(response.status_code)
                + str(dump.dump_all(response).decode("utf-8"))
                + "  ожидалось - 204"
            )
            f.write("findAndDeleteExistResource статус код - OK" + "\n")
    except Exception as e:
        print(f"error: {e}")


def formatTime(time):
    return datetime.datetime.strftime(
        datetime.datetime.fromisoformat(str(time)), "%Y-%m-%d %H"
    )


def formatTimeToSeconds(time):
    return datetime.datetime.strftime(
        datetime.datetime.fromisoformat(str(time)), "%Y-%m-%d %H:%M:%S"
    )


def checkDomen(host, domen):
    response = requests.get(
        host + "/api/protection/v1/meta/domain_available/",
        {"url": domen},
        headers=auth(access_token),
    )

    # assert response.text == 0
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    f.write("checkDomen мета ручка на проверку домена. статус код. 1/2 - OK" + "\n")
    assert domen in response.json()["is_available"], (
        "Ошибка в нахождении домена, пришло - "
        + str(response.json()["is_available"])
        + "  ожидалось -"
        + domen
    )
    f.write("checkDomen мета ручка на проверку домена. is_available. 2/2 - OK" + "\n")

    response = requests.get(
        host + "/api/protection/v1/meta/origins/",
        {"url": domen},
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    f.write("checkDomen мета ручка на проверку origin. статус код. 1/2 - OK" + "\n")
    ip = response.json()[0]
    # assert str(ipaddress.ip_address("194.58..174")) == "194.58..174"
    assert str(ipaddress.ip_address(ip)) == ip, (
        "невалидный ip адрес - " + ip + " комментарий " + str(ipaddress.ip_address(ip))
    )
    f.write("checkDomen мета ручка на проверку origin. ip. 2/2 - OK" + "\n")
    global origin_ip
    origin_ip = ip


def test_healthcheck(host):
    response = requests.get(host + "/api/protection/v1/healthcheck/", {})
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    assert response.json() == "OK", (
        "Ошибка в ответе, пришло - " + str(response.json()) + "   ожидалось - 'OK'"
    )

    response = requests.get(host + "/api/resource/v1/healthcheck/", {})
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    assert response.json() == "OK", (
        "Ошибка в ответе, пришло - " + str(response.json()) + "   ожидалось - 'OK'"
    )

    response = requests.get(host + "/api/healthcheck/", {})
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    assert response.json() == "OK", (
        "Ошибка в ответе, пришло - " + str(response.json()) + "   ожидалось - 'OK'"
    )

    response = requests.get(host + "/api/payment/v1/healthcheck/", {})
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    assert response.json() == "OK", (
        "Ошибка в ответе, пришло - " + str(response.json()) + "   ожидалось - 'OK'"
    )


# @pytest.mark.skip(reason="no way of currently testing this")
def test_iam(iam_url, login):
    response = requests.post(
        iam_url + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": login["login"],
            "password": login["password"],
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    f.write("test_iam статус код 1/4 - OK" + "\n")
    token = response.json()["access_token"]
    decoded_header = jwt.get_unverified_header(token)
    decoded_payload = jwt.decode(token, options={"verify_signature": False})

    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + "  ожидалось - 'JWT'"
    )
    f.write("test_iam токен typ 2/4 - OK" + "\n")
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["typ"]
        + "  ожидалось - 'JWT-SolarCloud'"
    )
    f.write("test_iam токен kid 3/4 - OK" + "\n")

    # assert datetime.datetime.fromtimestamp(decoded_payload["iat"]) == formatTime(datetime.datetime.now(pytz.timezone("UTC")))
    # assert (len(token) >= 1070), "Ошибка в длине токена, пришло - " + str(len(token)) + "  ожидалось - 1081"
    assert decoded_payload["email"] == login["login"], (
        "Ошибка в email токена, пришло - "
        + decoded_payload["email"]
        + "  ожидалось - "
        + login[0]
    )
    f.write("test_iam email токена 4/4 - OK" + "\n")

    global access_token
    access_token = token

    global refresh_token
    refresh_token = response.json()["refresh_token"]


def test_createResource(host, getdomain):
    # findAndDeleteExistResource(host, getdomain)
    time.sleep(1)
    checkDomen(host, getdomain)

    domains = [{"url": getdomain}]
    response = requests.post(
        host + "/api/resource/v1/",
        {},
        {"name": "auto_test_resource", "domains": domains},
        headers=auth(access_token),
    )

    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 201"
    )
    f.write("test_createResource статус код ресурса 1/4 - OK" + "\n")
    assert response.json()["name"] == "auto_test_resource", (
        "Ошибка в name, пришло - "
        + response.json()["name"]
        + "  ожидалось - auto_test_resource"
    )
    f.write("test_createResource name ресурса - 2/4 OK" + "\n")
    assert response.json()["domains"][0]["url"] == getdomain, (
        "Ошибка в url, пришло - "
        + response.json()["domains"][0]["url"]
        + "  ожидалось - "
        + getdomain
    )
    f.write("test_createResource url ресурса 4/4 - OK" + "\n")

    global dns_txt_verify_token
    global domain_id
    global resource_id

    dns_txt_verify_token = response.json()["dns_txt_verify_token"]
    domain_id = response.json()["domains"][0]["id"]
    resource_id = response.json()["id"]
    # time.sleep(15)
    # checkAfterDomainsMoving (host,getdomain,[[domain_id,getdomain]])


def test_getResource(host, getdomain):
    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    f.write("test_getResource статус код ресурса 1/6 - OK" + "\n")
    assert response.json()["name"] == "auto_test_resource", (
        "Ошибка в name, пришло - "
        + response.json()["name"]
        + "  ожидалось - auto_test_resource"
    )
    f.write("test_getResource name ресурса 2/6 - OK" + "\n")
    # assert response.json()["status"]== "enabled", "Ошибка в status, пришло - " + response.json()["status"] + "  ожидалось - enabled"
    # f.write("test_getResource status ресурса 3/6 - OK" + '\n')
    assert response.json()["dns_txt_verify_token"] == dns_txt_verify_token, (
        "Ошибка в dns_txt_verify_token, пришло - "
        + response.json()["dns_txt_verify_token"]
        + "  ожидалось - "
        + dns_txt_verify_token
    )
    f.write("test_getResource dns_txt_verify_token ресурса 4/6 - OK" + "\n")
    assert response.json()["domains"][0]["url"] == getdomain, (
        "Ошибка в url, пришло - "
        + response.json()["domains"][0]["url"]
        + "  ожидалось - "
        + getdomain
    )
    f.write("test_getResource url ресурса 5/6 - OK" + "\n")
    assert response.json()["domains"][0]["id"] == domain_id, (
        "Ошибка в id, пришло - "
        + response.json()["domains"][0]["id"]
        + "  ожидалось - "
        + domain_id
    )
    f.write("test_getResource id ресурса 6/6 - OK" + "\n")


def test_getResources(host, getdomain):
    response = requests.get(host + "/api/resource/v1/", {}, headers=auth(access_token))
    resource_count = response.json()["total_count"]
    anb = False
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    f.write("test_getResources. статус код ресурса. 1/2 - OK" + "\n")
    for i in range(int(resource_count)):
        anb = response.json()["items"][i]["domains"][0]["url"] == getdomain
        if anb == True:
            break
    assert anb, "Не нашлось ресурса с доменом - " + getdomain + "  ожидалось - 200"
    f.write(
        "test_getResources. найден ресурс с доменом - "
        + getdomain
        + ". 2/2"
        + "OK"
        + "\n"
    )


def test_createWebProtection(host, getdomain):
    origins = [
        {
            "data": origin_ip,
            "weight": "50",
            "fail_timeout": "1",
            "max_fails": "1",
            "mode": "primary",
            "target_port": 443,
        }
    ]
    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id),
        {},
        {
            "geoip_mode": "disabled",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": False,
            "status": "enabled",
            "origins": origins,
            "is_enabled": True,
        },
        headers=auth(access_token),
    )

    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 201"
    )
    f.write("test_createWebProtection статус код 1/24 - OK" + "\n")
    global origin_ip_id
    origin_ip_id = response.json()["origins"][0]["id"]

    global dns_a_security
    dns_a_security = response.json()["dns_a_security"]

    assert response.json()["geoip_mode"] == "disabled", (
        "Ошибка в geoip_mode, пришло - "
        + response.json()["geoip_mode"]
        + "  ожидалось - disabled"
    )
    f.write("test_createWebProtection geoip_mode 2/24 - OK" + "\n")
    assert response.json()["redirect_to_https_enabled"] == True, (
        "Ошибка в redirect_to_https_enabled, пришло - "
        + response.json()["redirect_to_https_enabled"]
        + "  ожидалось - True"
    )
    f.write("test_createWebProtection redirect_to_https_enabled 3/24 - OK" + "\n")
    assert response.json()["redirect_from_www_enabled"] == True, (
        "Ошибка в redirect_from_www_enabled, пришло - "
        + response.json()["redirect_from_www_enabled"]
        + "  ожидалось - True"
    )
    f.write("test_createWebProtection redirect_from_www_enabled 4/24 - OK" + "\n")
    assert response.json()["iphash_enabled"] == False, (
        "Ошибка в iphash_enabled, пришло - "
        + str(response.json()["iphash_enabled"])
        + "  ожидалось - False"
    )
    f.write("test_createWebProtection iphash_enabled 5/24 - OK" + "\n")
    assert response.json()["is_enabled"] == True, (
        "Ошибка в is_enabled, пришло - "
        + response.json()["is_enabled"]
        + "  ожидалось - True"
    )
    f.write("test_createWebProtection is_enabled 6/24 - OK" + "\n")
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - "
        + response.json()["id"]
        + "  ожидалось - "
        + resource_id
    )
    f.write("test_createWebProtection id 7/24 - OK" + "\n")
    assert response.json()["name"] == "auto_test_resource", (
        "Ошибка в name, пришло - "
        + response.json()["name"]
        + "  ожидалось - auto_test_resource"
    )
    f.write("test_createWebProtection name 8/24 - OK" + "\n")
    assert response.json()["status"] == "enabled", (
        "Ошибка в status, пришло - "
        + response.json()["status"]
        + "  ожидалось - enabled"
    )
    f.write("test_createWebProtection status 9/24 - OK" + "\n")
    assert response.json()["geoip_list"] == [], (
        "Ошибка в geoip_list, пришло - "
        + response.json()["geoip_list"]
        + "  ожидалось - []"
    )
    f.write("test_createWebProtection geoip_list 10/24 - OK" + "\n")

    # if host == "https://api.p.rtsl.onl":
    #  assert response.json()["dns_a_security"] == "195.18.201.7", "Ошибка в dns_a_security, пришло - " + response.json()["dns_a_security"] + "  ожидалось - 255.255.255.255"
    #  f.write("test_createWebProtection dns_a_security 11/24 - OK" + '\n')
    # elif host == "https://api.solarspace.pro":
    #  assert response.json()["dns_a_security"] == "195.18.27.150", "Ошибка в dns_a_security, пришло - " + response.json()["dns_a_security"] + "  ожидалось - 195.18.27.150"
    #  f.write("test_createWebProtection dns_a_security 11/24 - OK" + '\n')

    assert response.json()["origins"][0]["data"] == origin_ip, (
        "Ошибка в data, пришло - "
        + response.json()["origins"][0]["data"]
        + " ожидалось - "
        + origin_ip
    )
    f.write("test_createWebProtection data 12/24 - OK" + "\n")
    assert response.json()["origins"][0]["weight"] == 50, (
        "Ошибка в weight, пришло - "
        + response.json()["origins"][0]["weight"]
        + " ожидалось - 50"
    )
    f.write("test_createWebProtection weight 13/24 - OK" + "\n")
    assert response.json()["origins"][0]["fail_timeout"] == 1, (
        "Ошибка в fail_timeout, пришло - "
        + response.json()["origins"][0]["fail_timeout"]
        + " ожидалось - 1"
    )
    f.write("test_createWebProtection fail_timeout 14/24 - OK" + "\n")
    assert response.json()["origins"][0]["max_fails"] == 1, (
        "Ошибка в max_fails, пришло - "
        + response.json()["origins"][0]["max_fails"]
        + " ожидалось - 1"
    )
    f.write("test_createWebProtection max_fails 15/24 - OK" + "\n")
    assert response.json()["origins"][0]["mode"] == "primary", (
        "Ошибка в mode, пришло - "
        + response.json()["origins"][0]["mode"]
        + " ожидалось - primary"
    )
    f.write("test_createWebProtection mode 16/24 - OK" + "\n")
    assert response.json()["origins"][0]["target_port"] == 443, (
        "Ошибка в target_port, пришло - "
        + response.json()["origins"][0]["target_port"]
        + " ожидалось - 0"
    )
    f.write("test_createWebProtection target_port 17/24 - OK" + "\n")
    assert response.json()["domains"][0]["url"] == getdomain, (
        "Ошибка в url, пришло - "
        + response.json()["domains"][0]["url"]
        + " ожидалось - "
        + getdomain
    )
    f.write("test_createWebProtection url 18/24 - OK" + "\n")
    assert response.json()["domains"][0]["id"] == domain_id, (
        "Ошибка в id, пришло - "
        + response.json()["domains"][0]["id"]
        + " ожидалось - "
        + domain_id
    )
    f.write("test_createWebProtection id 19/24 - OK" + "\n")
    assert response.json()["domains"][0]["certificate"]["status"] == None, (
        "Ошибка в certificate status, пришло - "
        + response.json()["domains"][0]["certificate"]["status"]
        + " ожидалось - None"
    )
    f.write("test_createWebProtection certificate status 20/24 - OK" + "\n")
    assert response.json()["blacklist"] == [], (
        "Ошибка в blacklist, пришло - "
        + response.json()["blacklist"]
        + " ожидалось - []"
    )
    f.write("test_createWebProtection blacklist 21/24 - OK" + "\n")
    assert response.json()["whitelist"] == [], (
        "Ошибка в whitelist, пришло - "
        + response.json()["whitelist"]
        + " ожидалось - []"
    )
    f.write("test_createWebProtection whitelist 22/24 - OK" + "\n")
    assert response.json()["botshield"]["is_enabled"] == False, (
        "Ошибка в botshield, пришло - "
        + response.json()["botshield"]["is_enabled"]
        + " ожидалось - False"
    )
    f.write("test_createWebProtection botshield 23/24 - OK" + "\n")
    assert response.json()["waf_controller"]["is_enabled"] == False, (
        "Ошибка в waf_controller, пришло - "
        + response.json()["waf_controller"]["is_enabled"]
        + " ожидалось - False"
    )
    f.write("test_createWВebProtection waf_controller 24/24 - OK" + "\n")


# for i in range(50):
#   response = requests.get(host + "/api/protection/v1/"+ str(resource_id),{}, headers = auth(access_token))
#   anb =  response.status_code == 200, "Ошибка в статус коде, пришло - " + str(response.status_code)+ str(response.url) +str(dump.dump_all(response).decode('utf-8')) + " ожидалось - 200"
#   assert anb
#   print(i)
#    time.sleep(6)
#   if anb == False:
#       break
#


# @pytest.mark.skip(reason="пока поломано, раскоментить как починят SCPL-842")
def test_updateResource(host):
    response = requests.put(
        host + "/api/resource/v1/" + str(resource_id),
        json={"name": "auto_test_resource123", "status": "disabled"},
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_updateResource. Пут ручка на редактирование ресурса. статус код. 1/4- OK"
        + "\n"
    )
    assert response.json()["name"] == "auto_test_resource123", (
        "Ошибка в name, пришло - "
        + response.json()["name"]
        + " ожидалось - auto_test_resource123"
    )
    f.write(
        "test_updateResource. Пут ручка на редактирование ресурса.  name. 2/4 - OK"
        + "\n"
    )
    # assert response.json()["status"]== "disabled", "Ошибка в status, пришло - " + response.json()["status"] + " ожидалось - disabled"
    # f.write("test_updateResource. Пут ручка на редактирование ресурса. status. 3/4 - OK" + '\n')
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - " + response.json()["id"] + " ожидалось - " + resource_id
    )
    f.write(
        "test_updateResource. Пут ручка на редактирование ресурса. id. 4/4 - OK" + "\n"
    )

    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_updateResource. Гет ручка на получение ресурса. статус код. 1/4 - OK"
        + "\n"
    )
    assert response.json()["name"] == "auto_test_resource123", (
        "Ошибка в name, пришло - "
        + response.json()["name"]
        + " ожидалось - auto_test_resource123"
    )
    f.write(
        "test_updateResource name. Гет ручка на получение ресурса. name.  2/4  - OK"
        + "\n"
    )
    # assert response.json()["status"]== "disabled", "Ошибка в status, пришло - " + response.json()["status"] + " ожидалось - disabled"
    # f.write("test_updateResource status. Гет ручка на получение ресурса. status.  3/4 - OK" + '\n')
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - " + response.json()["id"] + " ожидалось - " + resource_id
    )
    f.write(
        "test_updateResource id. Гет ручка на получение ресурса. id. 4/4 - OK" + "\n"
    )

    response = requests.put(
        host + "/api/resource/v1/" + str(resource_id),
        json={"name": "auto_test_resource123", "status": "enabled"},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_updateResource. Пут ручка на редактирование ресурса. статус код. 1/2 - OK"
        + "\n"
    )
    # assert response.json()["status"]== "enabled", "Ошибка в status, пришло - " + response.json()["status"] + " ожидалось - enabled"
    # f.write("test_updateResource status. Пут ручка на редактирование ресурса. status. 2/2  - OK" + '\n')


def checkAfterDomainsMoving(host, getdomain, domens_arr):
    # теребим все домены по ресурсу
    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id) + "/domains/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "checkAfterDomainsMoving. гет ручка на все домены по ресурсу. статус код. 1/6 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == len(domens_arr), (
        "Ошибка в total_count, пришло - "
        + response.json()["total_count"]
        + " ожидалось - "
        + str(len(domens_arr))
    )
    f.write(
        "checkAfterDomainsMoving. гет ручка на все домены по ресурсу. total_count. 2/6 - OK"
        + "\n"
    )
    for i in range(len(response.json()["items"])):
        if response.json()["items"][i]["url"] in domens_arr[0][1]:
            assert response.json()["items"][i]["url"] == domens_arr[0][1], (
                "Ошибка в url, пришло - "
                + response.json()["items"][i]["url"]
                + " ожидалось - "
                + domens_arr[0][1]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на все домены по ресурсу. url. 3/6 - OK"
                + "\n"
            )
            assert response.json()["items"][i]["id"] == domens_arr[0][0], (
                "Ошибка в id, пришло - "
                + response.json()["items"][i]["id"]
                + " ожидалось - "
                + domens_arr[0][0]
            )
            f.write(
                "checkAfterDomainsMoving. гет на все домены по ресурсу. id. 4/6 - OK"
                + "\n"
            )
        elif response.json()["items"][i]["url"] in domens_arr[1][1]:
            assert response.json()["items"][i]["url"] == domens_arr[1][1], (
                "Ошибка в url, пришло - "
                + response.json()["items"][i]["url"]
                + " ожидалось - "
                + domens_arr[1][1]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на все домены по ресурсу. url. 5/6 - OK"
                + "\n"
            )
            assert response.json()["items"][i]["id"] == domens_arr[1][0], (
                "Ошибка в id, пришло - "
                + response.json()["items"][i]["id"]
                + " ожидалось - "
                + domens_arr[1][0]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на все домены по ресурсу. id. 6/6 - OK"
                + "\n"
            )
        else:
            assert False, "Ошибка нахождении ресурса по домену"

    # теребим ресурс, а в нем домены
    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id), {}, headers=auth(access_token)
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    for i in range(len(response.json()["domains"])):
        if response.json()["domains"][i]["url"] in domens_arr[0][1]:
            assert response.json()["domains"][i]["url"] == domens_arr[0][1], (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + domens_arr[0][1]
            )
            f.write(
                "checkAfterDomainsMoving. Гет ручка на конкретный ресурс. url. 1/4 - OK"
                + "\n"
            )
            assert response.json()["domains"][i]["id"] == domens_arr[0][0], (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + domens_arr[0][0]
            )
            f.write(
                "checkAfterDomainsMoving. Гет ручка на конкретный ресурс. id. 2/4 - OK"
                + "\n"
            )
        elif response.json()["domains"][i]["url"] in domens_arr[1][1]:
            assert response.json()["domains"][i]["url"] == domens_arr[1][1], (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + domens_arr[1][1]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на конкретный ресурс. url. 3/4 - OK"
                + "\n"
            )
            assert response.json()["domains"][i]["id"] == domens_arr[1][0], (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + domens_arr[1][0]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на конкретный ресурс id 4/4 - OK"
                + "\n"
            )
        else:
            assert False, "Ошибка нахождении ресурса по домену"

    # теребим все ресурсы, находим нужный, а в нем теребим домены
    response = requests.get(host + "/api/resource/v1/", {}, headers=auth(access_token))
    resource_count = response.json()["total_count"]
    anb = False
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "checkAfterDomainsMoving. ручка на все ресурсы. статус код. 1/5 - OK" + "\n"
    )
    # лютая срань: сначала нашли в списке всех ресурсов наш ресурс, потом выудили его айди, потом в этом ресурсе теребим все домены, как потеребили - ливаем нахуй
    for i in range(int(resource_count)):
        anb = response.json()["items"][i]["domains"][0]["url"] == getdomain
        if anb == True:
            for j in range(len(response.json()["items"][i]["domains"])):
                if response.json()["items"][i]["domains"][j]["url"] in domens_arr[0][1]:
                    assert (
                        response.json()["items"][i]["domains"][j]["url"]
                        == domens_arr[0][1]
                    ), (
                        "Ошибка в url, пришло - "
                        + str(response.json()["items"][i]["domains"][j]["url"])
                        + " ожидалось - "
                        + str(domens_arr[0][1])
                    )
                    f.write(
                        "checkAfterDomainsMoving. гет ручка на все ресурсы. url. 2/5 - OK"
                        + "\n"
                    )
                    assert (
                        response.json()["items"][i]["domains"][j]["id"]
                        == domens_arr[0][0]
                    ), (
                        "Ошибка в id, пришло - "
                        + str(response.json()["items"][i]["domains"][j]["id"])
                        + " ожидалось - "
                        + str(domens_arr[0][0])
                    )
                    f.write(
                        "checkAfterDomainsMoving. гет ручка на все ресурсы. url. 3/5 - OK"
                        + "\n"
                    )
                elif (
                    response.json()["items"][i]["domains"][j]["url"] in domens_arr[1][1]
                ):
                    assert (
                        response.json()["items"][i]["domains"][j]["url"]
                        == domens_arr[1][1]
                    ), (
                        "Ошибка в url, пришло - "
                        + str(response.json()["items"][i]["domains"][j]["url"])
                        + " ожидалось - "
                        + str(domens_arr[1][1])
                    )
                    f.write(
                        "checkAfterDomainsMoving. гет ручка на все ресурсы. url. 4/5 - OK"
                        + "\n"
                    )
                    assert (
                        response.json()["items"][i]["domains"][j]["id"]
                        == domens_arr[1][0]
                    ), (
                        "Ошибка в id, пришло - "
                        + str(response.json()["items"][i]["domains"][j]["id"])
                        + " ожидалось - "
                        + str(domens_arr[1][1])
                    )
                    f.write(
                        "checkAfterDomainsMoving. гет ручка на все ресурсы. id. 5/5 - OK"
                        + "\n"
                    )
                else:
                    assert False, "Ошибка нахождении ресурса по домену"
        break

    # меняем имя ресурса, а в нем теребим домены
    response = requests.put(
        host + "/api/resource/v1/" + str(resource_id),
        json={"name": "auto_test_resource", "status": "enabled"},
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "checkAfterDomainsMoving. пут ручка на редактирование ресурса. статус код. 1/7 - OK"
        + "\n"
    )
    assert response.json()["name"] == "auto_test_resource", (
        "Ошибка в name, пришло - "
        + str(response.json()["name"])
        + " ожидалось - auto_test_resource"
    )
    f.write(
        "checkAfterDomainsMoving. пут ручка на редактирование ресурса. name. 2/7 - OK"
        + "\n"
    )
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["id"])
        + " ожидалось - "
        + str(resource_id)
    )
    f.write(
        "checkAfterDomainsMoving. пут ручка на редактирование ресурса. id. 3/7 - OK"
        + "\n"
    )
    for i in range(len(response.json()["domains"])):
        if response.json()["domains"][i]["url"] in domens_arr[0][1]:
            assert response.json()["domains"][i]["url"] == domens_arr[0][1], (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + domens_arr[0][1]
            )
            f.write(
                "checkAfterDomainsMoving. пут ручка на редактирование ресурса. url. 4/7 - OK"
                + "\n"
            )
            assert response.json()["domains"][i]["id"] == domens_arr[0][0], (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + domens_arr[0][0]
            )
            f.write(
                "checkAfterDomainsMoving. пут ручка на редактирование ресурса. url. 5/7 - OK"
                + "\n"
            )
        elif response.json()["domains"][i]["url"] in domens_arr[1][1]:
            assert response.json()["domains"][i]["url"] == domens_arr[1][1], (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + domens_arr[1][1]
            )
            f.write(
                "checkAfterDomainsMoving ручка на редактирование ресурса. url. 6/7 - OK"
                + "\n"
            )
            assert response.json()["domains"][i]["id"] == domens_arr[1][0], (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + domens_arr[1][0]
            )
            f.write(
                "checkAfterDomainsMoving ручка на редактирование ресурса. url. 7/7 - OK"
                + "\n"
            )
        else:
            assert False, "Ошибка нахождении ресурса по домену"

    # теребим поочередно каждый из доменов
    for i in range(len(domens_arr)):
        response = requests.get(
            host
            + "/api/resource/v1/"
            + str(resource_id)
            + "/domains/"
            + str(domens_arr[i][0]),
            {},
            headers=auth(access_token),
        )
        assert response.status_code == 200, (
            "Ошибка в статус коде, пришло - "
            + str(response.status_code)
            + str(response.url)
            + str(dump.dump_all(response).decode("utf-8"))
            + " ожидалось - 200"
        )
        f.write(
            "checkAfterDomainsMoving. гет ручка на конкретный домен. статус код. 1/5 - OK"
            + "\n"
        )
        if response.json()["url"] in domens_arr[0][1]:
            assert response.json()["url"] == domens_arr[0][1], (
                "Ошибка в url, пришло - "
                + response.json()["url"]
                + " ожидалось - "
                + domens_arr[0][1]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на конкретный домен. url. 2/5 - OK"
                + "\n"
            )
            assert response.json()["id"] == domens_arr[0][0], (
                "Ошибка в id, пришло - "
                + response.json()["id"]
                + " ожидалось - "
                + domens_arr[0][0]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на конкретный домен. id. 3/5 - OK"
                + "\n"
            )
        elif response.json()["url"] in domens_arr[1][1]:
            assert response.json()["url"] == domens_arr[1][1], (
                "Ошибка в url, пришло - "
                + response.json()["url"]
                + " ожидалось - "
                + domens_arr[1][1]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на конкретный домен. url. 4/5 - OK"
                + "\n"
            )
            assert response.json()["id"] == domens_arr[1][0], (
                "Ошибка в id, пришло - "
                + response.json()["id"]
                + " ожидалось - "
                + domens_arr[1][0]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на конкретный домен. id. 5/5 - OK"
                + "\n"
            )
        else:
            assert False, "Ошибка нахождении ресурса по домену"

    # теребим веб защиту, а в ней домены
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "checkAfterDomainsMoving. гет ручка на веб защиту. статус код. 1/5 - OK" + "\n"
    )
    for i in range(len(response.json()["domains"])):
        if response.json()["domains"][i]["url"] in domens_arr[0][1]:
            assert response.json()["domains"][i]["url"] == domens_arr[0][1], (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + domens_arr[0][1]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на веб защиту. url. 2/5 - OK" + "\n"
            )
            assert response.json()["domains"][i]["id"] == domens_arr[0][0], (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + domens_arr[0][0]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на веб защиту. id. 3/5 - OK" + "\n"
            )
        elif response.json()["domains"][i]["url"] in domens_arr[1][1]:
            assert response.json()["domains"][i]["url"] == domens_arr[1][1], (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + domens_arr[1][1]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на веб защиту. url. 4/5 - OK" + "\n"
            )
            assert response.json()["domains"][i]["id"] == domens_arr[1][0], (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + domens_arr[1][0]
            )
            f.write(
                "checkAfterDomainsMoving. гет ручка на веб защиту. id. 5/5 - OK" + "\n"
            )
        else:
            assert False, "Ошибка нахождении ресурса по домену"

    # теребим все веб защиты, находим нужную, а в ней теребим домены
    response = requests.get(
        host + "/api/protection/v1/", {}, headers=auth(access_token)
    )
    resource_count = response.json()["total_count"]
    anb = False
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "checkAfterDomainsMoving. гет ручка на все веб защиты. статус код. 1/5 - OK"
        + "\n"
    )
    # лютая срань: сначала нашли в списке всех веб защит нашу , потом выудили его айди, потом в этой веб защите теребим все домены, как потеребили - ливаем нахуй
    for i in range(int(resource_count)):
        anb = response.json()["items"][i]["domains"][0]["url"] == getdomain
        if anb == True:
            for j in range(len(response.json()["items"][i]["domains"])):
                if response.json()["items"][i]["domains"][j]["url"] in domens_arr[0][1]:
                    assert (
                        response.json()["items"][i]["domains"][j]["url"]
                        == domens_arr[0][1]
                    ), (
                        "Ошибка в url, пришло - "
                        + response.json()["items"][i]["domains"][j]["url"]
                        + " ожидалось - "
                        + domens_arr[0][1]
                    )
                    f.write(
                        "checkAfterDomainsMoving. гет ручка на все веб защиты. url. 2/5 - OK"
                        + "\n"
                    )
                    assert (
                        response.json()["items"][i]["domains"][j]["id"]
                        == domens_arr[0][0]
                    ), (
                        "Ошибка в url, пришло - "
                        + response.json()["items"][i]["domains"][j]["url"]
                        + " ожидалось - "
                        + domens_arr[0][0]
                    )
                    f.write(
                        "checkAfterDomainsMoving. гет ручка на все веб защиты. id. 3/5 - OK"
                        + "\n"
                    )
                elif (
                    response.json()["items"][i]["domains"][j]["url"] in domens_arr[1][1]
                ):
                    assert (
                        response.json()["items"][i]["domains"][j]["url"]
                        == domens_arr[1][1]
                    ), (
                        "Ошибка в url, пришло - "
                        + response.json()["items"][i]["domains"][j]["url"]
                        + " ожидалось - "
                        + domens_arr[1][1]
                    )
                    f.write(
                        "checkAfterDomainsMoving. гет ручка на все веб защиты. url. 4/5 - OK"
                        + "\n"
                    )
                    assert (
                        response.json()["items"][i]["domains"][j]["id"]
                        == domens_arr[1][0]
                    ), (
                        "Ошибка в url, пришло - "
                        + response.json()["items"][i]["domains"][j]["url"]
                        + " ожидалось - "
                        + domens_arr[1][0]
                    )
                    f.write(
                        "checkAfterDomainsMoving. гет ручка на все веб защиты. id. 5/5 - OK"
                        + "\n"
                    )
                else:
                    assert False, "Ошибка нахождении ресурса по домену"
        break


def test_domains(host, getdomain, getmirror):
    # findAndDeleteExistResource (host, getmirror) костыль

    checkAfterDomainsMoving(host, getdomain, [[domain_id, getdomain]])

    response = requests.post(
        host + "/api/resource/v1/" + str(resource_id) + "/domains/",
        {},
        [
            {
                "url": getmirror,
            }
        ],
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write("test_domains. пост ручка на домен. статус код. 1/2 - OK" + "\n")
    assert response.json()[0]["url"] == getmirror, (
        "Ошибка в url, пришло, пришло - "
        + response.json()[0]["url"]
        + " ожидалось - "
        + getmirror
    )
    f.write("test_domains. пост ручка на домен. url. 2/2 - OK" + "\n")
    global mirror_id
    mirror_id = response.json()[0]["id"]

    checkAfterDomainsMoving(
        host, getdomain, [[mirror_id, getmirror], [domain_id, getdomain]]
    )

    response = requests.delete(
        host + "/api/resource/v1/" + str(resource_id) + "/domains/",
        params={"did": mirror_id},
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    f.write("test_domains. делит ручка на домен. статус код. 1/1 - OK" + "\n")

    checkAfterDomainsMoving(host, getmirror, [[domain_id, getdomain]])

    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id) + "/domains/",
        {},
        headers=auth(access_token),
    )
    # теребим все домены по ресурсу
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    f.write("test_domains. гет ручка на все домены. статус код. 1/2 - OK" + "\n")
    assert response.json()["total_count"] == len(response.json()["items"]), (
        "Ошибка в total_count, пришло - "
        + response.json()["total_count"]
        + " ожидалось - "
        + str(len(response.json()["items"]))
    )
    f.write("test_domains. гет ручка на все домены. total_count. 2/2 - OK" + "\n")
    for i in range(len(response.json()["items"])):
        assert response.json()["items"][i]["url"] != getmirror, (
            "Ошибка в url, пришло - "
            + response.json()["items"][i]["url"]
            + " ожидалось - "
            + str(getmirror)
        )
        f.write("test_domains. гет ручка на все домены. url. 1/2 - OK" + "\n")
        assert response.json()["items"][i]["id"] != mirror_id, (
            "Ошибка в id, пришло - "
            + str(response.json()["items"][i]["id"])
            + " ожидалось - "
            + str(mirror_id)
        )
        f.write("test_domains. гет ручка на все домены. id. 2/2 - OK" + "\n")

    # теребим ресурс, а в нем домены
    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id), {}, headers=auth(access_token)
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_domains. гет ручка на ресурс. статус код. 1/1 - OK" + "\n")
    for i in range(len(response.json()["domains"])):
        assert response.json()["domains"][i]["url"] != getmirror, (
            "Ошибка в domains, пришло - "
            + str(response.json()["domains"][i]["url"])
            + " ожидалось - 204"
            + getmirror
        )
        f.write("test_domains. гет ручка на ресурс. url. 1/2 - OK" + "\n")
        assert response.json()["domains"][i]["id"] != mirror_id, (
            "Ошибка в id, пришло - "
            + str(response.json()["domains"][i]["id"])
            + " ожидалось - 204"
            + str(mirror_id)
        )
        f.write("test_domains. гет ручка на ресурс. id. 2/2 - OK" + "\n")

    # теребим все ресурсы, находим нужный, а в нем теребим домены
    response = requests.get(host + "/api/resource/v1/", {}, headers=auth(access_token))
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    resource_count = response.json()["total_count"]
    anb = False

    f.write("test_domains. гет ручка на все ресурсы. статус код. 1/1 - OK" + "\n")
    # лютая срань: сначала нашли в списке всех ресурсов наш ресурс, потом выудили его айди, потом в этом ресурсе теребим все домены, как потеребили - ливаем нахуй
    for i in range(int(resource_count)):
        anb = response.json()["items"][i]["domains"][0]["url"] == getdomain
        if anb == True:
            for j in range(len(response.json()["items"][i]["domains"])):
                assert response.json()["items"][i]["domains"][j]["url"] != getmirror, (
                    "Ошибка в url, пришло - "
                    + response.json()["items"][i]["domains"][j]["url"]
                    + " ожидалось - "
                    + str(getmirror)
                )
                f.write("test_domains. гет ручка на все ресурсы. url. 1/2 - OK" + "\n")
                assert response.json()["items"][i]["domains"][j]["id"] != mirror_id, (
                    "Ошибка в id, пришло - "
                    + str(response.json()["items"][i]["domains"][j]["id"])
                    + " ожидалось - "
                    + str(mirror_id)
                )
                f.write("test_domains. гет ручка на все ресурсы. id. 2/2 - OK" + "\n")
        break

    # меняем имя ресурса, а в нем теребим домены
    response = requests.put(
        host + "/api/resource/v1/" + str(resource_id),
        json={"name": "auto_test_resource", "status": "enabled"},
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_domains. пут ручка на ресурс. статус код. 1/3 - OK" + "\n")
    assert response.json()["name"] == "auto_test_resource", (
        "Ошибка в name, пришло - "
        + str(response.json()["name"])
        + " ожидалось - auto_test_resource"
    )
    f.write("test_domains. пут ручка на ресурс. name. 2/3 - OK" + "\n")
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["id"])
        + " ожидалось - "
        + str(resource_id)
    )
    f.write("test_domains. пут ручка на ресурс. id. 3/3 - OK" + "\n")
    for i in range(len(response.json()["domains"])):
        assert response.json()["domains"][i]["url"] != getmirror, (
            "Ошибка в url, пришло - "
            + response.json()["domains"][i]["url"]
            + " ожидалось - "
            + str(getmirror)
        )
        f.write("test_domains. пут ручка на ресурс. url. 1/2 - OK" + "\n")
        assert response.json()["domains"][i]["id"] != mirror_id, (
            "Ошибка в id, пришло - "
            + str(response.json()["domains"][i]["id"])
            + " ожидалось - "
            + str(mirror_id)
        )
        f.write("test_domains. пут ручка на ресурс. id. 2/2 - OK" + "\n")

    # теребим веб защиту, а в ней домены
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_domains. гет ручка на веб защиту. статус код. 1/1 - OK" + "\n")
    for i in range(len(response.json()["domains"])):
        assert response.json()["domains"][i]["url"] != getmirror, (
            "Ошибка в url, пришло - "
            + response.json()["domains"][i]["url"]
            + " ожидалось - "
            + str(getmirror)
        )
        f.write("test_domains. гет ручка на веб защиту. url. 1/2 - OK" + "\n")
        assert response.json()["domains"][i]["id"] != mirror_id, (
            "Ошибка в id, пришло - "
            + str(response.json()["domains"][i]["id"])
            + " ожидалось - "
            + str(mirror_id)
        )
        f.write("test_domains. гет ручка на веб защиту. id. 2/2 - OK" + "\n")

    # теребим все веб защиты, находим нужную, а в ней теребим домены
    response = requests.get(
        host + "/api/protection/v1/", {}, headers=auth(access_token)
    )
    resource_count = response.json()["total_count"]
    anb = False
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_domains. гет ручка на все веб защиты. статус код. 1/1 - OK" + "\n")
    # лютая срань: сначала нашли в списке всех веб защит нашу , потом выудили его айди, потом в этой веб защите теребим все домены, как потеребили - ливаем нахуй
    for i in range(int(resource_count)):
        anb = response.json()["items"][i]["domains"][0]["url"] == getdomain
        if anb == True:
            for j in range(len(response.json()["items"][i]["domains"])):
                assert response.json()["items"][i]["domains"][j]["url"] != getmirror, (
                    "Ошибка в url, пришло - "
                    + response.json()["items"][i]["domains"][j]["url"]
                    + " ожидалось - "
                    + str(getmirror)
                )
                f.write(
                    "test_domains. гет ручка на все веб защиты. url. 1/2 - OK" + "\n"
                )
                assert response.json()["items"][i]["domains"][j]["id"] != mirror_id, (
                    "Ошибка в id, пришло - "
                    + str(response.json()["items"][i]["domains"][j]["id"])
                    + " ожидалось - "
                    + str(mirror_id)
                )
                f.write(
                    "test_domains. гет ручка на все веб защиты. id. 2/2 - OK" + "\n"
                )
        break

    response = requests.post(
        host + "/api/resource/v1/" + str(resource_id) + "/domains/",
        {},
        [
            {
                "url": getmirror,
            }
        ],
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write("test_domains. пост ручка на домен. статус код. 1/2 - OK" + "\n")
    assert response.json()[0]["url"] == getmirror, (
        "Ошибка в url, пришло - "
        + response.json()[0]["url"]
        + " ожидалось - "
        + str(getmirror)
    )
    f.write("test_domains. пост ручка на домен. url. 2/2 - OK" + "\n")
    mirror_id = response.json()[0]["id"]


def test_validateDnsTxt(host, getdomain, getmirror):
    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id) + "/validate_dns/",
        {"did": domain_id},
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write("test_validateDnsTxt. гет ручка на домен. статус код. 1/1 - OK" + "\n")

    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_validateDnsTxt. гет ручка на веб защиту. статус код. 1/1 - OK" + "\n")
    for i in range(2):
        if response.json()["domains"][i]["url"] == getdomain:
            assert response.json()["domains"][i]["url"] == getdomain, (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + str(getdomain)
            )
            f.write("test_validateDnsTxt. гет ручка на ресурс. url. 1/3 - OK" + "\n")
            assert response.json()["domains"][i]["id"] == domain_id, (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + str(domain_id)
            )
            f.write("test_validateDnsTxt. гет ручка на ресурс. id. 2/3 - OK" + "\n")
            assert response.json()["domains"][i]["verification_status"] == "awaited", (
                "Ошибка в verification_status, пришло - "
                + response.json()["domains"][i]["verification_status"]
                + " ожидалось - awaited"
            )
            f.write(
                "test_validateDnsTxt. гет ручка на ресурс. verification_status. 3/3 - OK"
                + "\n"
            )
        elif response.json()["domains"][i]["url"] == getmirror:
            assert response.json()["domains"][i]["url"] == getmirror, (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + getmirror
            )
            f.write("test_validateDnsTxt. гет ручка на ресурс. url. 1/3 - OK" + "\n")
            assert response.json()["domains"][i]["id"] == mirror_id, (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + str(mirror_id)
            )
            f.write("test_validateDnsTxt. гет ручка на ресурс. id. 2/3 - OK" + "\n")
            assert response.json()["domains"][i]["verification_status"] == "invalid", (
                "Ошибка в verification_status, пришло - "
                + response.json()["domains"][i]["verification_status"]
                + " ожидалось - invalid"
            )
            f.write(
                "test_validateDnsTxt. гет ручка на ресурс. verification_status. 3/3 - OK"
                + "\n"
            )
        else:
            False, "Ошибка нахождении ресурса по домену"

    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id) + "/validate_dns/",
        {"did": mirror_id},
        headers=auth(access_token),
    )
    assert response.status_code == 201
    f.write(
        "test_validateDnsTxt. гет ручка на validate_dns. статус код. 1/1 - OK" + "\n"
    )

    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200
    f.write("test_validateDnsTxt. гет ручка на ресурс. статус код. 1/1 - OK" + "\n")
    for i in range(2):
        if response.json()["domains"][i]["url"] == getdomain:
            assert response.json()["domains"][i]["url"] == getdomain, (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + str(getdomain)
            )
            f.write("test_validateDnsTxt. гет ручка на ресурс. url. 1/3 - OK" + "\n")
            assert response.json()["domains"][i]["id"] == domain_id, (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + str(domain_id)
            )
            f.write("test_validateDnsTxt. гет ручка на ресурс. id. 2/3 - OK" + "\n")
            assert response.json()["domains"][i]["verification_status"] == "awaited", (
                "Ошибка в verification_status, пришло - "
                + response.json()["domains"][i]["verification_status"]
                + " ожидалось - awaited"
            )
            f.write(
                "test_validateDnsTxt. гет ручка на ресурс. verification_status. 3/3 - OK"
                + "\n"
            )
        elif response.json()["domains"][i]["url"] == getmirror:
            assert response.json()["domains"][i]["url"] == getmirror, (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + str(getdomain)
            )
            f.write("test_validateDnsTxt. гет ручка на ресурс. url. 1/3 - OK" + "\n")
            assert response.json()["domains"][i]["id"] == mirror_id, (
                "Ошибка в id, пришло - "
                + response.json()["domains"][i]["id"]
                + " ожидалось - "
                + str(domain_id)
            )
            f.write("test_validateDnsTxt. гет ручка на ресурс. id. 2/3 - OK" + "\n")
            assert response.json()["domains"][i]["verification_status"] == "awaited", (
                "Ошибка в verification_status, пришло - "
                + response.json()["domains"][i]["verification_status"]
                + " ожидалось - awaited"
            )
            f.write(
                "test_validateDnsTxt. гет ручка на ресурс. verification_status. 3/3 - OK"
                + "\n"
            )
        else:
            assert False, "Ошибка нахождении ресурса по домену"


def checkProtections(
    host,
    domain=getdomain,
    https=True,
    www=True,
    iphash=True,
    geoip="disabled",
    geoip_list=["AU", "US"],
    waf_controller=False,
    origins={},
    blacklist=[],
    whitelist=[],
    ssl_type="missing",
    certificate=[None, None],
    botshield=False,
    upstream_scheme="https",
):  # ждем правок от бэка, как поправят, сменить значение по умолчанию у geoip_list на []
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. статус код. 1/11 - OK" + "\n"
    )
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["id"])
        + " ожидалось - "
        + str(resource_id)
    )
    f.write("test_checkProtections. гет ручка на веб защиту. id. 2/11 - OK" + "\n")
    # assert response.json()["domains"][0]["url"] == getdomain
    assert response.json()["redirect_to_https_enabled"] == https, (
        "Ошибка в redirect_to_https_enabled, пришло - "
        + str(response.json()["redirect_to_https_enabled"])
        + " ожидалось - "
        + str(https)
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. redirect_to_https_enabled. 3/11 - OK"
        + "\n"
    )
    assert response.json()["upstream_scheme"] == upstream_scheme, (
        "Ошибка в upstream_scheme, пришло - "
        + str(response.json()["upstream_scheme"])
        + " ожидалось - "
        + str(upstream_scheme)
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. upstream_scheme. 3/11 - OK"
        + "\n"
    )
    assert response.json()["redirect_from_www_enabled"] == www, (
        "Ошибка в redirect_from_www_enabled, пришло - "
        + str(response.json()["redirect_from_www_enabled"])
        + " ожидалось - "
        + str(www)
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. redirect_from_www_enabled. 4/11 - OK"
        + "\n"
    )
    assert response.json()["iphash_enabled"] == iphash, (
        "Ошибка в id, пришло - "
        + str(response.json()["iphash_enabled"])
        + " ожидалось - "
        + str(iphash)
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. iphash_enabled. 5/11 - OK"
        + "\n"
    )
    assert response.json()["geoip_mode"] == geoip, (
        "Ошибка в geoip_mode, пришло - "
        + str(response.json()["geoip_mode"])
        + " ожидалось - "
        + str(geoip)
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. geoip_mode. 6/11 - OK" + "\n"
    )
    assert response.json()["geoip_list"].sort() == geoip_list.sort(), (
        "Ошибка в geoip_list, пришло - "
        + (response.json()["geoip_list"].sort())
        + " ожидалось - "
        + geoip_list.sort()
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. geoip_list. 7/11 - OK" + "\n"
    )
    assert response.json()["waf_controller"]["is_enabled"] == waf_controller, (
        "Ошибка в waf_controller, пришло - "
        + str(response.json()["waf_controller"]["is_enabled"])
        + " ожидалось - "
        + str(waf_controller)
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. waf_controller. 8/11 - OK"
        + "\n"
    )
    assert response.json()["whitelist"] == whitelist, (
        "Ошибка в id, пришло - "
        + str(response.json()["whitelist"])
        + " ожидалось - "
        + str(whitelist)
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. whitelist. 9/11 - OK" + "\n"
    )
    assert response.json()["blacklist"] == blacklist, (
        "Ошибка в blacklist, пришло - "
        + str(response.json()["blacklist"])
        + " ожидалось - "
        + str(blacklist)
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. blacklist. 10/11 - OK" + "\n"
    )
    assert response.json()["botshield"]["is_enabled"] == botshield, (
        "Ошибка в waf_controller, пришло - "
        + str(response.json()["botshield"]["is_enabled"])
        + " ожидалось - "
        + str(botshield)
    )
    f.write(
        "test_checkProtections. гет ручка на веб защиту. botshield. 11/11 - OK" + "\n"
    )

    for j in range(len(response.json()["domains"])):
        if response.json()["domains"][j]["url"] == domain:
            assert response.json()["domains"][j]["ssl_type"] == ssl_type, (
                "Ошибка в ssl_type, пришло - "
                + str(response.json()["domains"][j]["ssl_type"])
                + " ожидалось - "
                + str(ssl_type)
            )
            f.write(
                "test_checkProtections. гет ручка на веб защиту. ssl_type. 1/3 - OK"
                + "\n"
            )
            assert (
                response.json()["domains"][j]["certificate"]["status"] == certificate[1]
            ), (
                "Ошибка в certificate status, пришло - "
                + str(response.json()["domains"][j]["certificate"]["status"])
                + " ожидалось - "
                + str(certificate[1])
            )
            f.write(
                "test_checkProtections. гет ручка на веб защиту. certificate status. 2/3 - OK"
                + "\n"
            )
            assert (
                response.json()["domains"][j]["certificate"]["fingerprint"]
                == certificate[0]
            ), (
                "Ошибка в certificate fingerprint, пришло - "
                + str(response.json()["domains"][j]["certificate"]["fingerprint"])
                + " ожидалось - "
                + str(certificate[0])
            )
            f.write(
                "test_checkProtections. гет ручка на веб защиту. certificate fingerprint. 3/3 - OK"
                + "\n"
            )
    if origins != {}:
        for i in range(len(response.json()["origins"])):
            anb = response.json()["origins"][i]["data"] == origins["data"]
            if anb == True:
                assert response.json()["origins"][i] == origins, (
                    "Ошибка в origins, пришло - "
                    + str(response.json()["origins"][i])
                    + " ожидалось - "
                    + str(origins)
                )
                f.write(
                    "test_checkProtections. гет ручка на веб защиту. тело ответа. 1/1 - OK"
                    + "\n"
                )
            break

    # проверили что ничего не поменялось
    response = requests.get(
        host + "/api/protection/v1/", {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
        + str(response.json())
    )
    resource_count = response.json()["total_count"]
    anb = False

    f.write(
        "test_checkProtections. гет ручка на веб защиту. статус код. 1/9 - OK" + "\n"
    )
    for i in range(int(resource_count)):
        anb = response.json()["items"][i]["domains"][0]["url"] == domain
        if anb == True:
            assert response.json()["items"][i]["redirect_to_https_enabled"] == https, (
                "Ошибка в redirect_to_https_enabled, пришло - "
                + str(response.json()["items"][i]["redirect_to_https_enabled"])
                + " ожидалось - "
                + str(https)
            )
            f.write(
                "test_checkProtections. гет ручка на все веб защиты. redirect_to_https_enabled. 2/9 - OK"
                + "\n"
            )
            assert response.json()["items"][i]["upstream_scheme"] == upstream_scheme, (
                "Ошибка в upstream_scheme, пришло - "
                + str(response.json()["items"][i]["upstream_scheme"])
                + " ожидалось - "
                + str(upstream_scheme)
            )
            f.write(
                "test_checkProtections. гет ручка на веб защиту. upstream_scheme. 3/11 - OK"
                + "\n"
            )
            assert response.json()["items"][i]["redirect_from_www_enabled"] == www, (
                "Ошибка в redirect_from_www_enabled, пришло - "
                + str(response.json()["items"][i]["redirect_from_www_enabled"])
                + " ожидалось - "
                + str(www)
            )
            f.write(
                "test_checkProtections. гет ручка на все веб защиты. redirect_from_www_enabled. 3/9 - OK"
                + "\n"
            )
            assert response.json()["items"][i]["iphash_enabled"] == iphash, (
                "Ошибка в iphash_enabled, пришло - "
                + str(response.json()["items"][i]["iphash_enabled"])
                + " ожидалось - "
                + str(iphash)
            )
            f.write(
                "test_checkProtections. гет ручка на все веб защиты. iphash_enabled. 4/9 - OK"
                + "\n"
            )
            assert response.json()["items"][i]["geoip_mode"] == geoip, (
                "Ошибка в geoip_mode, пришло - "
                + str(response.json()["items"][i]["geoip_mode"])
                + " ожидалось - "
                + str(geoip)
            )
            f.write(
                "test_checkProtections. гет ручка на все веб защиты. geoip_mode. 5/9 - OK"
                + "\n"
            )
            assert (
                response.json()["items"][i]["geoip_list"].sort() == geoip_list.sort()
            ), (
                "Ошибка в geoip_list, пришло - "
                + str(response.json()["items"][i]["geoip_list"].sort())
                + " ожидалось - "
                + str(geoip_list.sort())
            )
            f.write(
                "test_checkProtections. гет ручка на все веб защиты. geoip_list. 6/9 - OK"
                + "\n"
            )
            assert (
                response.json()["items"][i]["waf_controller"]["is_enabled"]
                == waf_controller
            ), (
                "Ошибка в waf_controller, пришло - "
                + str(response.json()["items"][i]["waf_controller"]["is_enabled"])
                + " ожидалось - "
                + str(waf_controller)
            )
            f.write(
                "test_checkProtections. гет ручка на все веб защиты. waf_controller. 7/9 - OK"
                + "\n"
            )
            assert (
                response.json()["items"][i]["botshield"]["is_enabled"] == botshield
            ), (
                "Ошибка в botshield, пришло - "
                + str(response.json()["items"][i]["botshield"]["is_enabled"])
                + " ожидалось - "
                + str(botshield)
            )
            f.write(
                "test_checkProtections. гет ручка на все веб защиты. botshield. 8/9 - OK"
                + "\n"
            )
            for j in range(len(response.json()["items"][i]["domains"])):
                if response.json()["items"][i]["domains"][j]["url"] == domain:
                    assert (
                        response.json()["items"][i]["domains"][j]["ssl_type"]
                        == ssl_type
                    ), (
                        "Ошибка в ssl_type, пришло - "
                        + str(response.json()["items"][i]["domains"][j]["ssl_type"])
                        + " ожидалось - "
                        + str(ssl_type)
                    )
                    f.write(
                        "test_checkProtections. гет ручка на все веб защиты. ssl_type. 9/9 - OK"
                        + "\n"
                    )
            if origins != {}:
                for j in range(len(response.json()["items"][i]["origins"])):
                    bbb = (
                        response.json()["items"][i]["origins"][j]["data"]
                        == origins["data"]
                    )
                    if bbb == True:
                        assert response.json()["items"][i]["origins"][j] == origins, (
                            "Ошибка в iphash_enabled, пришло - "
                            + str(response.json()["items"][i]["origins"][j])
                            + " ожидалось - "
                            + str(origins)
                        )
                        f.write(
                            "test_checkProtections. гет ручка на все веб защиты. тело ответа. 1/1 - OK"
                            + "\n"
                        )
                    break
        break


def test_protection(host):
    # дернули пут ручку, проверили что ничего не поменялось
    response = requests.put(
        host + "/api/protection/v1/" + str(resource_id),
        json={
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "upstream_scheme": "https",
            "id": resource_id,
        },
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_protection. put ручка на веб защиту статус код 1/5 - OK" + "\n")
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - "
        + (response.json()["id"])
        + " ожидалось - "
        + str(resource_id)
    )
    f.write("test_protection. put ручка на веб защиту. id. 2/5 - OK" + "\n")
    assert response.json()["redirect_to_https_enabled"] == True, (
        "Ошибка в redirect_to_https_enabled, пришло - "
        + str(response.json()["redirect_to_https_enabled"])
        + " ожидалось -True"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_to_https_enabled. 3/5 - OK"
        + "\n"
    )
    assert response.json()["redirect_from_www_enabled"] == True, (
        "Ошибка в redirect_from_www_enabled, пришло - "
        + str(response.json()["redirect_from_www_enabled"])
        + " ожидалось - True"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_from_www_enabled. 4/5 - OK"
        + "\n"
    )
    assert response.json()["iphash_enabled"] == True, (
        "Ошибка в iphash_enabled, пришло - "
        + str(response.json()["iphash_enabled"])
        + " ожидалось - True"
    )
    f.write("test_protection. put ручка на веб защиту. iphash_enabled. 5/5 - OK" + "\n")
    assert response.json()["upstream_scheme"] == "https", (
        "Ошибка в upstream_scheme, пришло - "
        + str(response.json()["upstream_scheme"])
        + " ожидалось - https"
    )
    f.write(
        "test_protection. put ручка на веб защиту. upstream_scheme. 5/5 - OK" + "\n"
    )

    # проверили что ничего не поменялось в ручках
    checkProtections(
        host, https=True, www=True, iphash=True, geoip="disabled", geoip_list=[]
    )

    response = requests.put(
        host + "/api/protection/v1/" + str(resource_id),
        json={
            "redirect_to_https_enabled": False,
            "redirect_from_www_enabled": False,
            "iphash_enabled": False,
            "upstream_scheme": "http",
            "id": resource_id,
        },
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_protection. put ручка на веб защиту. статус код. 1/5 - OK" + "\n")
    assert response.json()["upstream_scheme"] == "http", (
        "Ошибка в upstream_scheme, пришло - "
        + str(response.json()["upstream_scheme"])
        + " ожидалось - https"
    )
    f.write(
        "test_protection. put ручка на веб защиту. upstream_scheme. 5/5 - OK" + "\n"
    )
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["id"])
        + " ожидалось - "
        + str(resource_id)
    )
    f.write("test_protection. put ручка на веб защиту. id. 2/5 - OK" + "\n")
    assert response.json()["redirect_to_https_enabled"] == False, (
        "Ошибка в redirect_to_https_enabled, пришло - "
        + str(response.json()["redirect_to_https_enabled"])
        + " ожидалось - False"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_to_https_enabled. 3/5 - OK"
        + "\n"
    )
    assert response.json()["redirect_from_www_enabled"] == False, (
        "Ошибка в redirect_from_www_enabled, пришло - "
        + str(response.json()["redirect_from_www_enabled"])
        + " ожидалось - False"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_from_www_enabled. 4/5 - OK"
        + "\n"
    )
    assert response.json()["iphash_enabled"] == False, (
        "Ошибка в iphash_enabled, пришло - "
        + str(response.json()["iphash_enabled"])
        + " ожидалось - False"
    )
    f.write("test_protection. put ручка на веб защиту. iphash_enabled. 5/5 - OK" + "\n")

    checkProtections(
        host,
        https=False,
        www=False,
        iphash=False,
        geoip="disabled",
        geoip_list=[],
        upstream_scheme="http",
    )

    response = requests.put(
        host + "/api/protection/v1/" + str(resource_id),
        json={
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": False,
            "iphash_enabled": False,
            "geoip_mode": "allow_except",
            "upstream_scheme": "https",
            "id": resource_id,
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_protection. put ручка на веб защиту. статус код. 1/6 - OK" + "\n")
    assert response.json()["id"] == resource_id, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_protection. put ручка на веб защиту. id. 2/6 - OK" + "\n")
    assert response.json()["redirect_to_https_enabled"] == True, (
        "Ошибка в redirect_to_https_enabled, пришло - "
        + str(response.json()["redirect_to_https_enabled"])
        + " ожидалось - True"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_to_https_enabled. 3/6 - OK"
        + "\n"
    )
    assert response.json()["redirect_from_www_enabled"] == False, (
        "Ошибка в redirect_from_www_enabled, пришло - "
        + str(response.json()["redirect_from_www_enabled"])
        + " ожидалось - False"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_from_www_enabled. 4/6 - OK"
        + "\n"
    )
    assert response.json()["iphash_enabled"] == False, (
        "Ошибка в iphash_enabled, пришло - "
        + str(response.json()["iphash_enabled"])
        + " ожидалось - False"
    )
    f.write("test_protection. put ручка на веб защиту. iphash_enabled. 5/6 - OK" + "\n")
    assert response.json()["geoip_mode"] == "allow_except", (
        "Ошибка в geoip_mode, пришло - "
        + str(response.json()["geoip_mode"])
        + " ожидалось - allow_except"
    )
    f.write("test_protection. put ручка на веб защиту. geoip_mode. 6/6 - OK" + "\n")
    assert response.json()["upstream_scheme"] == "https", (
        "Ошибка в upstream_scheme, пришло - "
        + str(response.json()["upstream_scheme"])
        + " ожидалось - https"
    )
    f.write(
        "test_protection. put ручка на веб защиту. upstream_scheme. 5/5 - OK" + "\n"
    )

    checkProtections(
        host, https=True, www=False, iphash=False, geoip="allow_except", geoip_list=[]
    )

    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/geoip/",
        {},
        {
            "geoip_list": ["AU"],
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_protection. post ручка на geoip. статус код. 1/2 - OK" + "\n")
    assert response.json()["geoip_list"] == ["AU"], (
        "Ошибка в geoip_list, пришло - "
        + str(response.json()["geoip_list"])
        + " ожидалось - True"
        + str(["AU"])
    )
    f.write("test_protection. post ручка на geoip. geoip_list. 2/2 - OK" + "\n")

    checkProtections(
        host,
        https=True,
        www=False,
        iphash=False,
        geoip="allow_except",
        geoip_list=["AU"],
    )

    response = requests.put(
        host + "/api/protection/v1/" + str(resource_id),
        json={
            "geoip_mode": "deny_except",
            "redirect_from_www_enabled": True,
            "id": resource_id,
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_protection. put ручка на веб защиту. статус код. 1/6 - OK" + "\n")
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["id"])
        + " ожидалось - "
        + str(resource_id)
    )
    f.write("test_protection. put ручка на веб защиту. id. 2/6 - OK" + "\n")
    assert response.json()["redirect_to_https_enabled"] == True, (
        "Ошибка в redirect_to_https_enabled, пришло - "
        + str(response.json()["redirect_to_https_enabled"])
        + " ожидалось - True"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_to_https_enabled. 3/6 - OK"
        + "\n"
    )
    assert response.json()["redirect_from_www_enabled"] == True, (
        "Ошибка в redirect_from_www_enabled, пришло - "
        + str(response.json()["redirect_from_www_enabled"])
        + " ожидалось - True"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_from_www_enabled. 4/6 - OK"
        + "\n"
    )
    assert response.json()["iphash_enabled"] == False, (
        "Ошибка в iphash_enabled, пришло - "
        + str(response.json()["iphash_enabled"])
        + " ожидалось - False"
    )
    f.write("test_protection. put ручка на веб защиту. iphash_enabled. 5/6 - OK" + "\n")
    assert response.json()["geoip_mode"] == "deny_except", (
        "Ошибка в geoip_mode, пришло - "
        + str(response.json()["geoip_mode"])
        + " ожидалось - deny_except"
    )
    f.write("test_protection. put ручка на веб защиту. geoip_mode. 6/6 - OK" + "\n")

    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/geoip/",
        {},
        {
            "geoip_list": ["AU", "US"],
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_protection. post ручка на geoip. статус код. 1/2 - OK" + "\n")
    assert response.json()["geoip_list"].sort() == ["AU", "US"].sort(), (
        "Ошибка в geoip_list, пришло - "
        + str(response.json()["geoip_list"].sort())
        + " ожидалось - "
        + str(["AU", "US"].sort())
    )
    f.write("test_protection. post ручка на geoip. geoip_list. 2/2 - OK" + "\n")

    checkProtections(
        host,
        https=True,
        www=True,
        iphash=False,
        geoip="deny_except",
        geoip_list=["AU", "US"],
    )

    response = requests.put(
        host + "/api/protection/v1/" + str(resource_id),
        json={
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "geoip_mode": "disabled",
            "id": resource_id,
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_protection. put ручка на веб защиту. статус код. 1/6 - OK" + "\n")
    assert response.json()["id"] == resource_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["id"])
        + " ожидалось - "
        + str(resource_id)
    )
    f.write("test_protection. put ручка на веб защиту. id. 2/6 - OK" + "\n")
    assert response.json()["redirect_to_https_enabled"] == True, (
        "Ошибка в redirect_to_https_enabled, пришло - "
        + str(response.json()["redirect_to_https_enabled"])
        + " ожидалось - True"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_to_https_enabled. 3/6 - OK"
        + "\n"
    )
    assert response.json()["redirect_from_www_enabled"] == True, (
        "Ошибка в redirect_from_www_enabled, пришло - "
        + str(response.json()["redirect_from_www_enabled"])
        + " ожидалось - True"
    )
    f.write(
        "test_protection. put ручка на веб защиту. redirect_from_www_enabled. 4/6 - OK"
        + "\n"
    )
    assert response.json()["iphash_enabled"] == True, (
        "Ошибка в iphash_enabled, пришло - "
        + str(response.json()["iphash_enabled"])
        + " ожидалось - True"
    )
    f.write("test_protection. put ручка на веб защиту. iphash_enabled. 5/6 - OK" + "\n")
    assert response.json()["geoip_mode"] == "disabled", (
        "Ошибка в geoip_mode, пришло - "
        + str(response.json()["geoip_mode"])
        + " ожидалось - disabled"
    )
    f.write("test_protection. put ручка на веб защиту. geoip_mode. 6/6 - OK" + "\n")

    checkProtections(
        host,
        https=True,
        www=True,
        iphash=True,
        geoip="disabled",
        geoip_list=["AU", "US"],
    )  # ждем правок от бэка


def test_validateDnsA(host, getdomain, getmirror):
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/validate_dns/",
        {"did": domain_id},
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write("test_validateDnsA. гет ручка на validate_dns. статус код 1/1 - OK" + "\n")

    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_validateDnsA. гет ручка на веб защиту. статус код. 1/1 - OK" + "\n")
    for i in range(2):
        if response.json()["domains"][i]["url"] == getdomain:
            assert response.json()["domains"][i]["url"] == getdomain, (
                "Ошибка в url, пришло - "
                + response.json()["domains"][i]["url"]
                + " ожидалось - "
                + str(getdomain)
            )
            f.write("test_validateDnsA. гет ручка на веб защиту. url. 1/3 - OK" + "\n")
            assert response.json()["domains"][i]["id"] == domain_id, (
                "Ошибка в id, пришло - "
                + str(response.json()["domains"][i]["id"])
                + " ожидалось - "
                + str(domain_id)
            )
            f.write("test_validateDnsA. гет ручка на веб защиту. id. 2/3 - OK" + "\n")
            assert response.json()["domains"][i]["verified_status"] == "success", (
                "Ошибка в verified_status, пришло - "
                + response.json()["domains"][i]["verified_status"]
                + " ожидалось - awaited"
            )
            f.write(
                "test_validateDnsA. гет ручка на веб защиту. verified_status. 3/3 - OK"
                + "\n"
            )
        elif response.json()["domains"][i]["url"] == getmirror:
            assert response.json()["domains"][i]["url"] == getmirror, (
                "Ошибка в url, пришло - "
                + str(response.json()["domains"][i]["url"])
                + " ожидалось - "
                + str(getmirror)
            )
            f.write("test_validateDnsA. гет ручка на веб защиту. url. 1/3 - OK" + "\n")
            assert response.json()["domains"][i]["id"] == mirror_id, (
                "Ошибка в id, пришло - "
                + str(response.json()["domains"][i]["id"])
                + " ожидалось - "
                + str(mirror_id)
            )
            f.write("test_validateDnsA. гет ручка на веб защиту. id. 2/3 - OK" + "\n")
            assert response.json()["domains"][i]["verified_status"] == "invalid", (
                "Ошибка в verified_status, пришло - "
                + response.json()["domains"][i]["verified_status"]
                + " ожидалось - invalid"
            )
            f.write(
                "test_validateDnsA. гет ручка на веб защиту. verified_status. 3/3 - OK"
                + "\n"
            )
        else:
            assert False, "Нет домена в списке"

    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/validate_dns/",
        {"did": mirror_id},
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write("test_validateDnsA. гет ручка на validate_dns. статус код 1/1 - OK" + "\n")

    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_validateDnsA. гет ручка на веб защиту. статус код. 1/1 - OK" + "\n")
    for i in range(2):
        if response.json()["domains"][i]["url"] == getdomain:
            assert response.json()["domains"][i]["url"] == getdomain, (
                "Ошибка в url, пришло - "
                + str(response.json()["domains"][i]["url"])
                + " ожидалось - "
                + str(getdomain)
            )
            f.write("test_validateDnsA. гет ручка на веб защиту. url. 1/3 - OK" + "\n")
            assert response.json()["domains"][i]["id"] == domain_id, (
                "Ошибка в id, пришло - "
                + str(response.json()["domains"][i]["id"])
                + " ожидалось - "
                + str(domain_id)
            )
            f.write("test_validateDnsA. гет ручка на веб защиту. id. 2/3 - OK" + "\n")
            assert response.json()["domains"][i]["verified_status"] == "awaited", (
                "Ошибка в verified_status, пришло - "
                + str(response.json()["domains"][i]["verified_status"])
                + " ожидалось - awaited"
            )
            f.write(
                "test_validateDnsA. гет ручка на веб защиту. verified_status. 3/3 - OK"
                + "\n"
            )
        elif response.json()["domains"][i]["url"] == getmirror:
            assert response.json()["domains"][i]["url"] == getmirror, (
                "Ошибка в url, пришло - "
                + str(response.json()["domains"][i]["url"])
                + " ожидалось - "
                + str(getmirror)
            )
            f.write("test_validateDnsA. гет ручка на веб защиту. url. 1/3 - OK" + "\n")
            assert response.json()["domains"][i]["id"] == mirror_id, (
                "Ошибка в id, пришло - "
                + str(response.json()["domains"][i]["id"])
                + " ожидалось - "
                + str(mirror_id)
            )
            f.write("test_validateDnsA. гет ручка на веб защиту. id. 2/3 - OK" + "\n")
            assert response.json()["domains"][i]["verified_status"] == "awaited", (
                "Ошибка в verified_status, пришло - "
                + str(response.json()["domains"][i]["verified_status"])
                + " ожидалось - awaited"
            )
            f.write(
                "test_validateDnsA. гет ручка на веб защиту. verified_status. 3/3 - OK"
                + "\n"
            )
        else:
            assert False, "Нет домена в списке"


# @pytest.mark.skip(reason="no way of currently testing this")
def test_refreshToken(iam_url):
    global refresh_token
    response = requests.post(
        iam_url + "/api/login/oauth/refresh_token",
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
    f.write("test_refreshToken статус код 1/1 - OK" + "\n")

    token = response.json()["access_token"]
    decoded_header = jwt.get_unverified_header(token)
    decoded_payload = jwt.decode(token, options={"verify_signature": False})

    assert decoded_header["typ"] == "JWT", (
        "Ошибка в typ токена, пришло - " + decoded_header["typ"] + " ожидалось - 'JWT'"
    )
    f.write("test_refreshToken токен typ 2/4 - OK" + "\n")
    assert decoded_header["kid"] == "JWT-SolarCloud", (
        "Ошибка в kid токена, пришло - "
        + decoded_header["kid"]
        + " ожидалось - 'JWT-SolarCloud'"
    )
    f.write("test_refreshToken токен kid 3/4 - OK" + "\n")
    # assert datetime.datetime.fromtimestamp(decoded_payload["iat"]) == formatTime(datetime.datetime.now(pytz.timezone("UTC")))
    assert len(token) >= 1081, (
        "Ошибка в длине токена, пришло - " + str(len(token)) + " ожидалось - 1081"
    )
    f.write("test_refreshToken длина токена 4/4 - OK" + "\n")

    global access_token
    access_token = token

    refresh_token = response.json()["refresh_token"]


def test_WafController(host, getdomain, getmirror):
    # запрашиваем состояние ваф
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/waf/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )

    assert response.json()["is_enabled"] == False, (
        "Ошибка в is_enabled, пришло - "
        + str(response.json()["is_enabled"])
        + " ожидалось - False"
    )
    assert response.json()["lfi"] == True, (
        "Ошибка в lfi, пришло - " + str(response.json()["lfi"]) + " ожидалось - True"
    )
    assert response.json()["rce"] == True, (
        "Ошибка в rce, пришло - " + str(response.json()["rce"]) + " ожидалось - True"
    )
    assert response.json()["session"] == True, (
        "Ошибка в injection_php, пришло - "
        + str(response.json()["injection_php"])
        + " ожидалось - True"
    )
    assert response.json()["cross_site"] == True, (
        "Ошибка в generic, пришло - "
        + str(response.json()["generic"])
        + " ожидалось - True"
    )
    assert response.json()["injection_sql"] == True, (
        "Ошибка в cross_site, пришло - "
        + str(response.json()["cross_site"])
        + " ожидалось - True"
    )

    checkProtections(host, waf_controller=False)
    checkResourses(host, getdomain, getmirror)

    # меняем состояние is_enabled и injection_sql
    response = requests.put(
        host + "/api/protection/v1/" + str(resource_id) + "/waf/",
        json={
            "is_enabled": True,
            "injection_sql": False,
        },
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )

    assert response.json()["is_enabled"] == True, (
        "Ошибка в is_enabled, пришло - "
        + str(response.json()["is_enabled"])
        + " ожидалось - False"
    )
    assert response.json()["lfi"] == True, (
        "Ошибка в lfi, пришло - " + str(response.json()["lfi"]) + " ожидалось - True"
    )
    assert response.json()["rce"] == True, (
        "Ошибка в rce, пришло - " + str(response.json()["rce"]) + " ожидалось - True"
    )
    assert response.json()["session"] == True, (
        "Ошибка в injection_php, пришло - "
        + str(response.json()["injection_php"])
        + " ожидалось - True"
    )
    assert response.json()["cross_site"] == True, (
        "Ошибка в generic, пришло - "
        + str(response.json()["generic"])
        + " ожидалось - True"
    )
    assert response.json()["injection_sql"] == False, (
        "Ошибка в cross_site, пришло - "
        + str(response.json()["cross_site"])
        + " ожидалось - True"
    )

    checkProtections(host, waf_controller=True)
    checkResourses(host, getdomain, getmirror, waf_controller=True)

    # запрашиваем состояние ваф после смены
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/waf/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    assert response.json()["is_enabled"] == True, (
        "Ошибка в is_enabled, пришло - "
        + str(response.json()["is_enabled"])
        + " ожидалось - False"
    )
    assert response.json()["lfi"] == True, (
        "Ошибка в lfi, пришло - " + str(response.json()["lfi"]) + " ожидалось - True"
    )
    assert response.json()["rce"] == True, (
        "Ошибка в rce, пришло - " + str(response.json()["rce"]) + " ожидалось - True"
    )
    assert response.json()["session"] == True, (
        "Ошибка в injection_php, пришло - "
        + str(response.json()["injection_php"])
        + " ожидалось - True"
    )
    assert response.json()["cross_site"] == True, (
        "Ошибка в generic, пришло - "
        + str(response.json()["generic"])
        + " ожидалось - True"
    )
    assert response.json()["injection_sql"] == False, (
        "Ошибка в cross_site, пришло - "
        + str(response.json()["cross_site"])
        + " ожидалось - True"
    )

    response = requests.put(
        host + "/api/protection/v1/" + str(resource_id) + "/waf/",
        json={
            "is_enabled": False,
            "injection_sql": True,
        },
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )

    assert response.json()["injection_sql"] == True, (
        "Ошибка в is_enabled, пришло - "
        + str(response.json()["is_enabled"])
        + " ожидалось - False"
    )
    assert response.json()["is_enabled"] == False
    checkResourses(host, getdomain, getmirror)


def test_WafExeptions(host, getdomain, getmirror):
    # 1запросили список исключений по домену и зеркалу
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id, mirror_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["items"] == [], (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - []"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. items. 2/3 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 0, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 0"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 3/3 - OK"
        + "\n"
    )

    # добавили исключение для домена
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/save/",
        {},
        {
            "domain_id": domain_id,
            "host": getdomain,
            "path": "/string",
            "rule_id": "920420",
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключения waf. статус код. 1/6 - OK"
        + "\n"
    )
    assert response.json()["domain_id"] == domain_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(domain_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключения waf. domain_id. 2/6 - OK"
        + "\n"
    )
    assert response.json()["host"] == getdomain, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getdomain
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключения waf. host. 3/6 - OK"
        + "\n"
    )
    assert response.json()["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключения waf. path. 4/6 - OK"
        + "\n"
    )
    assert response.json()["rule_id"] == "920420", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 920420"
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключения waf. rule_id. 5/6 - OK"
        + "\n"
    )
    assert formatTime(response.json()["created_at"]) == formatTime(
        datetime.datetime.now(pytz.timezone("UTC"))
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + formatTime(datetime.datetime.now(pytz.timezone("UTC")))
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключения waf. created_at. 6/6 - OK"
        + "\n"
    )

    global domain_extention_date
    domain_extention_date = formatTime(response.json()["created_at"])

    global domain_extention_id
    domain_extention_id = response.json()["id"]

    # 2запросили список исключений по домену и зеркалу
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id, mirror_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/6 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["domain_id"] == domain_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(domain_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. domain_id. 2/6 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["host"] == getdomain, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getdomain
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. host. 3/6 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. path. 4/6 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["rule_id"] == "920420", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 920420"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. rule_id. 5/6 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][0]["created_at"]) == domain_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + domain_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. created_at. 6/6 - OK"
        + "\n"
    )

    # 1запросили список исключений по домену
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["domain_id"] == domain_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(domain_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. domain_id. 2/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["host"] == getdomain, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getdomain
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. host. 3/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. path. 4/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["rule_id"] == "920420", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 920420"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. rule_id. 5/7 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][0]["created_at"]) == domain_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + domain_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. created_at. 6/7 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 1, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 1"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 7/7 - OK"
        + "\n"
    )

    # 1запросили список исключений по зеркалу
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [mirror_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["items"] == [], (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - []"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. items. 2/3 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 0, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 0"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 3/3 - OK"
        + "\n"
    )

    # добавили исключение для зеркала
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/save/",
        {},
        {
            "domain_id": mirror_id,
            "host": getmirror,
            "path": "/string",
            "rule_id": "955001",
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключений waf. статус код. 1/6 - OK"
        + "\n"
    )
    assert response.json()["domain_id"] == mirror_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(mirror_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключений waf. domain_id. 2/6 - OK"
        + "\n"
    )
    assert response.json()["host"] == getmirror, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getmirror
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключений waf. host. 3/6 - OK"
        + "\n"
    )
    assert response.json()["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключений waf. path. 4/6 - OK"
        + "\n"
    )
    assert response.json()["rule_id"] == "955001", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 955001"
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключений waf. rule_id. 5/6 - OK"
        + "\n"
    )
    assert formatTime(response.json()["created_at"]) == formatTime(
        datetime.datetime.now(pytz.timezone("UTC"))
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + formatTime(datetime.datetime.now(pytz.timezone("UTC")))
    )
    f.write(
        "test_WafExeptions. пост ручка на добавление исключений waf. created_at. 6/6 - OK"
        + "\n"
    )

    global mirror_extention_date
    mirror_extention_date = formatTime(response.json()["created_at"])

    global mirror_extention_id
    mirror_extention_id = response.json()["id"]

    # должно вернуть только 1-е исключение
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id, mirror_id], "offset": 0, "limit": 1},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/8 - OK"
        + "\n"
    )
    assert len(response.json()["items"]) == 1, (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - 1"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. items. 2/8 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["domain_id"] == domain_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(domain_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. domain_id. 3/8 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["host"] == getdomain, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getdomain
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. host. 4/8 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. path. 5/8 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["rule_id"] == "920420", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 920420"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. rule_id. 6/8 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][0]["created_at"]) == domain_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + domain_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. created_at. 7/8 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 2, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 2"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 8/8 - OK"
        + "\n"
    )

    # должно вернуть только 2-е исключение
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id, mirror_id], "offset": 1, "limit": 1},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/8 - OK"
        + "\n"
    )
    assert len(response.json()["items"]) == 1, (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - 1"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. items. 2/8 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["domain_id"] == mirror_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(mirror_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. domain_id. 3/8 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["host"] == getmirror, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getmirror
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. host. 4/8 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. path. 5/8 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["rule_id"] == "955001", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 955001"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. rule_id. 6/8 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][0]["created_at"]) == mirror_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + mirror_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. created_at. 7/8 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 2, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 2"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 8/8 - OK"
        + "\n"
    )

    # должно вернуть ничего
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id, mirror_id], "offset": 2, "limit": 1},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["items"] == [], "Ошибка в items, пришло - " + str(
        response.json()["items"]
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. items. 2/3 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 2, "Ошибка в total_count, пришло - " + str(
        response.json()["total_count"]
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 3/3 - OK"
        + "\n"
    )

    # 3запросили список исключений по домену и зеркалу
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id, mirror_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/12 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["domain_id"] == domain_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(domain_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. domain_id. 2/12 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["host"] == getdomain, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getdomain
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. host. 3/12 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. path. 4/12 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["rule_id"] == "920420", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 920420"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. rule_id. 5/12 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][0]["created_at"]) == domain_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + domain_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. created_at. 6/12 - OK"
        + "\n"
    )
    assert response.json()["items"][1]["domain_id"] == mirror_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(mirror_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключeний waf. domain_id. 7/12 - OK"
        + "\n"
    )
    assert response.json()["items"][1]["host"] == getmirror, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getmirror
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключей waf. host. 8/12 - OK"
        + "\n"
    )
    assert response.json()["items"][1]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключей waf. path. 9/12 - OK"
        + "\n"
    )
    assert response.json()["items"][1]["rule_id"] == "955001", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 955001"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключей waf. rule_id. 10/12 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][1]["created_at"]) == mirror_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + mirror_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключей waf. created_at. 11/12 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 2, "Ошибка в total_count, пришло - " + str(
        response.json()["total_count"]
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 12/12 - OK"
        + "\n"
    )

    # 2запросили список исключений по домену
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["domain_id"] == domain_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(domain_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. domain_id. 2/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["host"] == getdomain, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getdomain
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. host. 3/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. path. 4/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["rule_id"] == "920420", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 920420"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. rule_id. 5/7 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][0]["created_at"]) == domain_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + domain_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. created_at. 6/7 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 1, "Ошибка в total_count, пришло - " + str(
        response.json()["total_count"]
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 7/7 - OK"
        + "\n"
    )

    # 2запросили список исключений по зеркалу
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [mirror_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["domain_id"] == mirror_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(mirror_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. domain_id. 2/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["host"] == getmirror, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getmirror
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. host. 3/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. path. 4/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["rule_id"] == "955001", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 955001"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. rule_id. 5/7 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][0]["created_at"]) == mirror_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + mirror_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. created_at. 6/7 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 1, "Ошибка в total_count, пришло - " + str(
        response.json()["total_count"]
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 7/7 - OK"
        + "\n"
    )

    # удалили исключение у домена
    response = requests.delete(
        host + "/api/protection/v1/waf/exceptions/" + str(domain_extention_id),
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
    )
    f.write(
        "test_WafExeptions. делит ручка на удаление исключений waf. статус код. 1/1 - OK"
        + "\n"
    )

    # 4запросили список исключений по домену и зеркалу
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id, mirror_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["domain_id"] == mirror_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(mirror_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. domain_id. 2/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["host"] == getmirror, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getmirror
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. host. 3/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. path. 4/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["rule_id"] == "955001", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 955001"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. rule_id. 5/7 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][0]["created_at"]) == mirror_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + mirror_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. created_at. 6/7 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 1, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 1"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 7/7 - OK"
        + "\n"
    )

    # 3запросили список исключений по домену
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["items"] == [], (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - []"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. items. 2/3 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 0, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 0"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 3/3 - OK"
        + "\n"
    )

    # 3запросили список исключений по зеркалу
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [mirror_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["domain_id"] == mirror_id, (
        "Ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(mirror_id)
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. domain_id. 2/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["host"] == getmirror, (
        "Ошибка в host, пришло - "
        + str(response.json()["host"])
        + " ожидалось - "
        + getmirror
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. host. 3/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["path"] == "/string", (
        "Ошибка в path, пришло - "
        + str(response.json()["path"])
        + " ожидалось - /string"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. path. 4/7 - OK"
        + "\n"
    )
    assert response.json()["items"][0]["rule_id"] == "955001", (
        "Ошибка в rule_id, пришло - "
        + str(response.json()["rule_id"])
        + " ожидалось - 955001"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключelaide waf. rule_id. 5/7 - OK"
        + "\n"
    )
    assert (
        formatTime(response.json()["items"][0]["created_at"]) == mirror_extention_date
    ), (
        "Ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - "
        + mirror_extention_date
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. created_at. 6/7 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 1, "Ошибка в total_count, пришло - " + str(
        response.json()["total_count"]
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 7/7 - OK"
        + "\n"
    )

    # удалили исключение у зеркала
    response = requests.delete(
        host + "/api/protection/v1/waf/exceptions/" + str(mirror_extention_id),
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    f.write(
        "test_WafExeptions. делит ручка на удаление исключения waf. статус код. 1/1 - OK"
        + "\n"
    )

    # 5запросили список исключений по домену и зеркалу
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id, mirror_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["items"] == [], (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - []"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. items. 2/3 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 0, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 0"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 3/3 - OK"
        + "\n"
    )

    # 4запросили список исключений по домену
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [domain_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["items"] == [], (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - []"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. items. 2/3 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 0, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 0"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 3/3 - OK"
        + "\n"
    )

    # 4запросили список исключений по зеркалу
    response = requests.post(
        host + "/api/protection/v1/waf/exceptions/get/",
        {},
        {"domain_ids": [mirror_id], "offset": 0, "limit": 10},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["items"] == [], (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - []"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. items. 2/3 - OK"
        + "\n"
    )
    assert response.json()["total_count"] == 0, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 0"
    )
    f.write(
        "test_WafExeptions. пост ручка на получение исключений waf. total_count. 3/3 - OK"
        + "\n"
    )


@pytest.mark.parametrize(
    "order_by",
    [
        ("DATE"),
        ("-DATE"),
        ("PATH"),
        ("-PATH"),
        ("RESP_CODE"),
        ("-RESP_CODE"),
        ("REQ_TYPE"),
        ("-REQ_TYPE"),
        ("HOST"),
        ("-HOST"),
    ],
)
def test_wafFails(host, order_by):
    response = requests.post(
        host + "/api/protection/v1/waf/fails/",
        {},
        {
            "domain_ids": [domain_id, mirror_id],
            "offset": 0,
            "limit": 10,
            "date_start": "2024-07-23T12:48:04.629Z",
            "date_end": "2024-07-24T12:48:04.629Z",
            "order_by": [order_by],
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_wafFails. пост ручка на получение исключений waf. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["items"] == [], (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - []"
    )
    f.write(
        "test_wafFails. пост ручка на получение исключений waf. items. 2/3 - OK" + "\n"
    )
    assert response.json()["total_count"] == 0, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + " ожидалось - 0"
    )
    f.write(
        "test_wafFails. пост ручка на получение исключений waf. total_count. 3/3 - OK"
        + "\n"
    )


def test_headers(host):
    # запрашивам пустой список хедеров
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_headers. гет ручка на получение хедеров. статус код. 1/2 - OK" + "\n")
    assert response.json() == [], "Ошибка в items, пришло - " + str(response.json())
    f.write("test_headers. гет ручка на получение хедеров. items. 2/2 - OK" + "\n")

    # создаем 1-й хедер
    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/",
        {},
        [{"key": "Sercret1", "value": "1231"}],
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write("test_headers. пост ручка на создание хедера. статус код. 1/3 - OK" + "\n")
    assert response.json()[0]["key"] == "Sercret1", (
        "Ошибка в key, пришло - "
        + str(response.json()[0]["key"])
        + " ожидалось - Sercret1"
    )
    f.write("test_headers. пост ручка на создание хедера. key. 2/3 - OK" + "\n")
    assert response.json()[0]["value"] == "1231", (
        "Ошибка в value, пришло - "
        + str(response.json()[0]["value"])
        + " ожидалось - 1231"
    )
    f.write("test_headers. пост ручка на создание хедера. value. 3/3 - OK" + "\n")

    header1_id = response.json()[0]["id"]

    # запрашивам первый созданный хедер ручкой на все хедеры
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_headers. гет ручка на получение хедеров. статус код. 1/4 - OK" + "\n")
    assert response.json()[0]["key"] == "Sercret1", (
        "Ошибка в key, пришло - "
        + str(response.json()[0]["key"])
        + " ожидалось - Sercret1"
    )
    f.write("test_headers. гет ручка на получение хедеров. key. 2/4 - OK" + "\n")
    assert response.json()[0]["value"] == "1231", (
        "Ошибка в value, пришло - "
        + str(response.json()[0]["value"])
        + " ожидалось - 1231"
    )
    f.write("test_headers. гет ручка на получение хедеров. value. 3/4 - OK" + "\n")
    assert response.json()[0]["id"] == header1_id, (
        "Ошибка в id, пришло - "
        + str(response.json()[0]["id"])
        + " ожидалось - "
        + str(header1_id)
    )
    f.write("test_headers. гет ручка на получение хедеров. id. 4/4 - OK" + "\n")

    # запрашивам первый созданный хедер ручкой на конкретный хедер
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/" + str(header1_id),
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_headers. гет ручка на получение хедеров. статус код. 1/4 - OK" + "\n")
    assert response.json()["key"] == "Sercret1", (
        "Ошибка в key, пришло - "
        + str(response.json()["key"])
        + " ожидалось - Sercret1"
    )
    f.write("test_headers. гет ручка на получение хедеров. key. 2/4 - OK" + "\n")
    assert response.json()["value"] == "1231", (
        "Ошибка в value, пришло - "
        + str(response.json()["value"])
        + " ожидалось - 1231"
    )
    f.write("test_headers. гет ручка на получение хедеров. value. 3/4 - OK" + "\n")
    assert response.json()["id"] == header1_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["id"])
        + " ожидалось - "
        + str(header1_id)
    )
    f.write("test_headers. гет ручка на получение хедеров. id. 4/4 - OK" + "\n")

    # создаем 2-й хедер
    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/",
        {},
        [{"key": "Sercret2", "value": "fffffff"}],
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write("test_headers. пост ручка на создание хедера. статус код. 1/3 - OK" + "\n")
    assert response.json()[0]["key"] == "Sercret2", (
        "Ошибка в key, пришло - "
        + str(response.json()[0]["key"])
        + " ожидалось - Sercret2"
    )
    f.write("test_headers. пост ручка на создание хедера. key. 2/3 - OK" + "\n")
    assert response.json()[0]["value"] == "fffffff", (
        "Ошибка в value, пришло - "
        + str(response.json()[0]["value"])
        + " ожидалось - ffffff"
    )
    f.write("test_headers. пост ручка на создание хедера. value. 3/3 - OK" + "\n")

    header2_id = response.json()[0]["id"]

    # запрашивам второй созданный хедер ручкой на конкретный хедер
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/" + str(header2_id),
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_headers. гет ручка на получение хедеров. статус код. 1/4 - OK" + "\n")
    assert response.json()["key"] == "Sercret2", (
        "Ошибка в key, пришло - "
        + str(response.json()["key"])
        + " ожидалось - Sercret2"
    )
    f.write("test_headers. гет ручка на получение хедеров. key. 2/4 - OK" + "\n")
    assert response.json()["value"] == "fffffff", (
        "Ошибка в value, пришло - "
        + str(response.json()["value"])
        + " ожидалось - ffffff"
    )
    f.write("test_headers. гет ручка на получение хедеров. value. 3/4 - OK" + "\n")
    assert response.json()["id"] == header2_id, (
        "Ошибка в id, пришло - "
        + str(response.json()["id"])
        + " ожидалось - "
        + str(header2_id)
    )
    f.write("test_headers. гет ручка на получение хедеров. id. 4/4 - OK" + "\n")

    # запрашивам все созданные хедер ручкой на все хедеры
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_headers. гет ручка на получение хедеров. статус код. 1/7 - OK" + "\n")
    assert response.json()[0]["key"] == "Sercret1", (
        "Ошибка в key, пришло - "
        + str(response.json()[0]["key"])
        + " ожидалось - Sercret1"
    )
    f.write("test_headers. гет ручка на получение хедеров. key. 2/7 - OK" + "\n")
    assert response.json()[0]["value"] == "1231", (
        "Ошибка в value, пришло - "
        + str(response.json()[0]["value"])
        + " ожидалось - 1231"
    )
    f.write("test_headers. гет ручка на получение хедеров. value. 3/7 - OK" + "\n")
    assert response.json()[0]["id"] == header1_id, (
        "Ошибка в id, пришло - "
        + str(response.json()[0]["id"])
        + " ожидалось - "
        + str(header1_id)
    )
    f.write("test_headers. гет ручка на получение хедеров. id. 4/7 - OK" + "\n")
    assert response.json()[1]["key"] == "Sercret2", (
        "Ошибка в key, пришло - "
        + str(response.json()[1]["key"])
        + " ожидалось - Sercret2"
    )
    f.write("test_headers. гет ручка на получение хедеров. key. 5/7 - OK" + "\n")
    assert response.json()[1]["value"] == "fffffff", (
        "Ошибка в value, пришло - "
        + str(response.json()[1]["value"])
        + " ожидалось - ffffff"
    )
    f.write("test_headers. гет ручка на получение хедеров. value. 6/7 - OK" + "\n")
    assert response.json()[1]["id"] == header2_id, (
        "Ошибка в id, пришло - "
        + str(response.json()[1]["id"])
        + " ожидалось - "
        + str(header2_id)
    )
    f.write("test_headers. гет ручка на получение хедеров. id. 7/7 - OK" + "\n")

    # удаляем 1-й хедер
    response = requests.delete(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/",
        params={"id": header1_id},
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    f.write("test_headers. делит ручка на хедер. статус код. 1/1 - OK" + "\n")

    # запрашивам оставшийся 2-й хедер ручкой на все хедеры
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200
    f.write("test_headers. гет ручка на получение хедеров. статус код. 1/4 - OK" + "\n")
    assert response.json()[0]["key"] == "Sercret2", (
        "Ошибка в key, пришло - "
        + str(response.json()[0]["key"])
        + " ожидалось - Sercret2"
    )
    f.write("test_headers. гет ручка на получение хедеров. key. 2/4 - OK" + "\n")
    assert response.json()[0]["value"] == "fffffff", (
        "Ошибка в value, пришло - "
        + str(response.json()[0]["value"])
        + " ожидалось - ffffff"
    )
    f.write("test_headers. гет ручка на получение хедеров. value. 3/4 - OK" + "\n")
    assert response.json()[0]["id"] == header2_id, (
        "Ошибка в id, пришло - "
        + str(response.json()[0]["id"])
        + " ожидалось - "
        + str(header2_id)
    )
    f.write("test_headers. гет ручка на получение хедеров. id. 4/4 - OK" + "\n")

    # удаляем 2-й хедер
    response = requests.delete(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/",
        params={"id": header2_id},
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    f.write("test_headers. делит ручка на хедер. статус код. 1/1 - OK" + "\n")

    # запрашивам пустой список хедеров после удаления
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_headers. гет ручка на получение хедеров. статус код. 1/2 - OK" + "\n")
    assert response.json() == [], (
        "Ошибка в теле ответа, пришло - " + str(response.json()) + " ожидалось - []"
    )
    f.write("test_headers. гет ручка на получение хедеров. тело. 2/2 - OK" + "\n")

    # запрашивам 1 созданный хедер ручкой на конкретный хедер (злой чел, негативный)
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/" + str(header1_id),
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 404, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 404"
    )
    f.write("test_headers. гет ручка на получение хедеров. статус код. 1/1 - OK" + "\n")

    # запрашивам 2 созданный хедер ручкой на конкретный хедер (злой чел, негативный)
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/headers/" + str(header2_id),
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 404, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 404"
    )
    f.write("test_headers. гет ручка на получение хедеров. статус код. 1/1 - OK" + "\n")


def test_origins(host):
    global origin_ip_id
    # запрашиваем ориджины
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/origins/",
        {},
        headers=auth(access_token),
    )
    origin = {
        "data": origin_ip,
        "weight": 50,
        "fail_timeout": 1,
        "max_fails": 1,
        "mode": "primary",
        "target_port": 443,
        "id": origin_ip_id,
    }
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_origins. гет ручка на получение ориджинов. статус код. 1/2 - OK" + "\n"
    )
    assert response.json()[0] == origin, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[0])
        + " ожидалось - "
        + str(origin)
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 2/2 - OK" + "\n")
    checkProtections(host, origins=origin)

    origin = {
        "data": "165.168.2.1",
        "weight": 98,
        "fail_timeout": 12,
        "max_fails": 31,
        "mode": "backup",
        "target_port": 2,
        "id": origin_ip_id,
    }
    origin2 = {
        "data": "165.168.2.2",
        "weight": 2,
        "fail_timeout": 3,
        "max_fails": 31,
        "mode": "primary",
        "target_port": 2,
        "id": origin_ip_id,
    }

    # редачим ориджин
    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/origins/",
        {},
        [origin, origin2],
        headers=auth(access_token),
    )

    # assert response.json() == response.url
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write(
        "test_origins. пост ручка на изменение ориджинов. статус код. 1/4 - OK" + "\n"
    )

    assert response.json()[0]["id"] != origin_ip_id, (
        "Ошибка в id, пришло - "
        + str(response.json()[0]["id"])
        + " ожидалось - "
        + str(origin_ip_id)
    )
    f.write("test_origins. пост ручка на изменение ориджинов. id. 2/4 - OK" + "\n")
    origin_ip_id = response.json()[0]["id"]
    origin["id"] = response.json()[0]["id"]

    origin2_ip_id = response.json()[1]["id"]
    origin2["id"] = response.json()[1]["id"]

    assert response.json()[0] == origin, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[0])
        + " ожидалось - "
        + str(origin)
    )
    f.write("test_origins. пост ручка на изменение ориджинов. тело. 3/4 - OK" + "\n")
    assert response.json()[1] == origin2, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[1])
        + " ожидалось - "
        + str(origin2)
    )
    f.write("test_origins. пост ручка на изменение ориджинов. тело. 4/4 - OK" + "\n")

    # запрашиваем ориджины
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/origins/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_origins. гет ручка на получение ориджинов. статус код. 1/3 - OK" + "\n"
    )
    assert response.json()[0] == origin, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[0])
        + " ожидалось - "
        + str(origin)
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 2/3 - OK" + "\n")
    assert response.json()[1] == origin2, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[1])
        + " ожидалось - "
        + str(origin2)
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 3/3 - OK" + "\n")

    checkProtections(host, origins=origin)
    checkProtections(host, origins=origin2)

    origin = {
        "data": origin_ip,
        "weight": 50,
        "fail_timeout": 1,
        "max_fails": 1,
        "mode": "primary",
        "target_port": 0,
        "id": origin_ip_id,
    }
    origin2 = {
        "data": "165.167.2.2",
        "weight": 22,
        "fail_timeout": 3,
        "max_fails": 31,
        "mode": "backup",
        "target_port": 2,
        "id": origin_ip_id,
    }

    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/origins/",
        {},
        [origin, origin2],
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write(
        "test_origins. пост ручка на добавление ориджинов. статус код. 1/5 - OK" + "\n"
    )

    assert response.json()[0]["id"] != origin_ip_id, (
        "Ошибка в id, пришло - "
        + str(response.json()[0]["id"])
        + " ожидалось - "
        + str(origin_ip_id)
    )
    f.write("test_origins. пост ручка на добавление ориджинов. id. 2/5 - OK" + "\n")
    assert response.json()[1]["id"] != origin2_ip_id, (
        "Ошибка в id, пришло - "
        + str(response.json()[1]["id"])
        + " ожидалось - "
        + str(origin2_ip_id)
    )
    f.write("test_origins. пост ручка на добавление ориджинов. id. 3/5 - OK" + "\n")
    origin_ip_id = response.json()[0]["id"]
    origin2_ip_id = response.json()[1]["id"]
    origin["id"] = response.json()[0]["id"]
    origin2["id"] = response.json()[1]["id"]

    assert response.json()[0] == origin, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[0])
        + " ожидалось - "
        + str(origin)
    )
    f.write("test_origins. пост ручка на добавление ориджинов. тело. 4/5 - OK" + "\n")
    assert response.json()[1] == origin2, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[1])
        + " ожидалось - "
        + str(origin2)
    )
    f.write("test_origins. пост ручка на добавление ориджинов. тело. 5/5 - OK" + "\n")

    # запрашиваем ориджины
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/origins/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_origins. гет ручка на получение ориджинов. статус код. 1/3 - OK" + "\n"
    )
    assert response.json()[0] == origin, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[0])
        + " ожидалось - "
        + str(origin)
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 2/3 - OK" + "\n")
    assert response.json()[1] == origin2, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[1])
        + " ожидалось - "
        + str(origin2)
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 3/3 - OK" + "\n")

    checkProtections(host, origins=origin)
    checkProtections(host, origins=origin2)

    response = requests.delete(
        host + "/api/protection/v1/" + str(resource_id) + "/origins/",
        params={"id": origin2_ip_id},
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    f.write("test_origins. делит ручка на ориджин. статус код. 1/1 - OK" + "\n")

    # запрашиваем ориджины
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/origins/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_origins. гет ручка на получение ориджинов. статус код. 1/3 - OK" + "\n"
    )
    assert response.json()[0] == origin, (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[0])
        + " ожидалось - "
        + str(origin)
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 2/3 - OK" + "\n")
    assert len(response.json()) == 1, (
        "Ошибка в теле ответа, пришло - "
        + str(len(response.json()))
        + " ожидалось - 1 "
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 3/3 - OK" + "\n")

    checkProtections(host, origins=origin)


@pytest.mark.parametrize("colour", ["black/", "white/"])
def test_checkIpList(host, colour):
    id_1 = 0
    id_2 = 0
    # запросили пустой список
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/list/" + colour,
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_origins. гет ручка на получение ориджинов. статус код. 1/2 - OK" + "\n"
    )
    assert response.json() == [], (
        "Ошибка в теле ответа, пришло - " + str(response.json()) + " ожидалось - []"
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 2/2 - OK" + "\n")

    # добавили 1 айпи адрес
    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/list/" + colour,
        {},
        [{"ip_data": "192.165.101.42"}],
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write(
        "test_origins. пост ручка на добавление ориджинов. статус код. 1/3 - OK" + "\n"
    )
    assert len(response.json()) == 1, (
        "Ошибка в длине тела ответа, пришло - "
        + str(len(response.json()))
        + " ожидалось - 1"
    )
    f.write("test_origins. пост ручка на добавление ориджинов. тело. 2/3 - OK" + "\n")
    assert response.json()[0]["ip_data"] == "192.165.101.42", (
        "Ошибка в теле ответа, пришло - "
        + str(response.json()[0]["ip_data"])
        + " ожидалось - 192.165.101.42"
    )
    f.write("test_origins. пост ручка на добавление ориджинов. тело. 3/3 - OK" + "\n")
    id_1 = response.json()[0]["id"]

    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/list/" + colour,
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_origins. гет ручка на получение ориджинов. статус код. 1/4 - OK" + "\n"
    )
    assert len(response.json()) == 1, (
        "Ошибка в длине тела ответа, пришло - "
        + str(len(response.json()))
        + " ожидалось - 1 "
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 2/4 - OK" + "\n")
    assert response.json()[0]["ip_data"] == "192.165.101.42/32", (
        "Ошибка в ip_data, пришло - "
        + str(response.json()[0]["ip_data"])
        + " ожидалось - 192.165.101.42/32"
    )
    f.write("test_origins. гет ручка на получение ориджинов. ip_data. 3/4 - OK" + "\n")
    assert response.json()[0]["id"] == id_1, (
        "Ошибка в id, пришло - "
        + str(response.json()[0]["id"])
        + " ожидалось - "
        + str(id_1)
    )
    f.write("test_origins. гет ручка на получение ориджинов. id. 4/4 - OK" + "\n")

    if colour == "black/":
        checkProtections(host, blacklist=[{"ip_data": "192.165.101.42/32", "id": id_1}])
    elif colour == "white/":
        checkProtections(host, whitelist=[{"ip_data": "192.165.101.42/32", "id": id_1}])

    # добавили еще 1 айпи адрес
    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/list/" + colour,
        {},
        [{"ip_data": "180.164.100.41"}],
        headers=auth(access_token),
    )
    # id_1 = id_1 + 1
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write(
        "test_origins. пост ручка на добавление ориджинов. статус код. 1/4 - OK" + "\n"
    )
    assert len(response.json()) == 1, (
        "Ошибка в длине тела ответа, пришло - "
        + str(len(response.json()))
        + " ожидалось - 1 "
    )
    f.write("test_origins. пост ручка на добавление ориджинов. тело. 2/4 - OK" + "\n")
    for i in range(2):
        anb = response.json()[i]["ip_data"] == "180.164.100.41"
        if anb == True:
            f.write(
                "test_origins. пост ручка на добавление ориджинов. ip_data. 4/4 - OK"
                + "\n"
            )
            id_2 = response.json()[i]["id"]
            break
    assert anb, (
        "Ошибка в ip_data, пришло - "
        + str(response.json()[0]["ip_data"])
        + " ожидалось - 180.164.100.41"
    )

    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/list/" + colour,
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_origins. гет ручка на получение ориджинов. статус код. 1/2 - OK" + "\n"
    )
    assert len(response.json()) == 2, (
        "Ошибка в длине тела ответа, пришло - "
        + str(len(response.json()))
        + " ожидалось - 2 "
    )
    f.write("test_origins. гет ручка на получение ориджинов. тело. 2/2 - OK" + "\n")

    for i in range(len(response.json())):
        if response.json()[i]["ip_data"] == "192.165.101.42/32":
            assert response.json()[i]["ip_data"] == "192.165.101.42/32", (
                "Ошибка в ip_data, пришло - "
                + str(response.json()[i]["ip_data"])
                + " ожидалось -192.165.101.42/32"
            )
            f.write(
                "test_origins. гет ручка на получение ориджинов. ip_data. 1/2 - OK"
                + "\n"
            )
            assert response.json()[i]["id"] == id_1, (
                "Ошибка в id, пришло - "
                + str(response.json()[i]["id"])
                + " ожидалось - "
                + str(id_1)
            )
            f.write(
                "test_origins. гет ручка на получение ориджинов. id. 2/2 - OK" + "\n"
            )
        elif response.json()[i]["ip_data"] == "180.164.100.41/32":
            assert response.json()[i]["ip_data"] == "180.164.100.41/32", (
                "Ошибка в ip_data, пришло - "
                + str(response.json()[i]["ip_data"])
                + " ожидалось - 180.164.100.41/32"
            )
            f.write(
                "test_origins. гет ручка на получение ориджинов. ip_data. 1/2 - OK"
                + "\n"
            )
            assert response.json()[i]["id"] == id_2, (
                "Ошибка в id, пришло - "
                + str(response.json()[i]["id"])
                + " ожидалось - "
                + str(id_2)
            )
            f.write(
                "test_origins. гет ручка на получение ориджинов. id. 2/2 - OK" + "\n"
            )
        else:
            assert False, "Нет домена в списке"

    if colour == "black/":
        checkProtections(
            host,
            blacklist=[
                {"ip_data": "192.165.101.42/32", "id": id_1},
                {"ip_data": "180.164.100.41/32", "id": id_2},
            ],
        )
    elif colour == "white/":
        checkProtections(
            host,
            whitelist=[
                {"ip_data": "192.165.101.42/32", "id": id_1},
                {"ip_data": "180.164.100.41/32", "id": id_2},
            ],
        )

    response = requests.delete(
        host + "/api/protection/v1/" + str(resource_id) + "/list/" + colour,
        params={"iplist_ids": id_1},
        headers=auth(access_token),
    )

    response = requests.delete(
        host + "/api/protection/v1/" + str(resource_id) + "/list/" + colour,
        params={"iplist_ids": id_2},
        headers=auth(access_token),
    )

    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/list/" + colour,
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_origins. гет ручка на получение ориджинов. статус код. 1/2 - OK" + "\n"
    )
    assert response.json() == [], "Список не пустой"
    f.write("test_origins. гет ручка на получение ориджинов. тело. 2/2 - OK" + "\n")
    checkProtections(host)


def checkSsl(host, sert, domen, domen_id, sub_domen):
    checkProtections(host, domain=domen)
    checkProtections(host, domain=sub_domen)

    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/ssl/",
        {},
        {"domain_id": domen_id, "ssl_type": "missing"},
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write("checkSsl. пост ручка на создание ssl. статус код. 1/2 - OK" + "\n")
    assert response.json()["detail"] == "Success", (
        "Ошибка в detail, пришло - "
        + str(response.json()["detail"])
        + " ожидалось - Success"
    )
    f.write("checkSsl. пост ручка на создание ssl. detail. 2/2 - OK" + "\n")

    checkProtections(host, domain=domen)
    checkProtections(host, domain=sub_domen)

    response = requests.post(
        host + "/api/protection/v1/" + str(resource_id) + "/ssl/",
        {},
        {  # будет исправление , надо будет как то обойти верификацию по днс А , для установки сертификата
            "domain_id": domen_id,
            "ssl_type": "custom",
            "certificate": sert["certificate"],
            "private_key": sert["private_key"],
        },
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )
    f.write("checkSsl. пост ручка на создание ssl. статус код. 1/2 - OK" + "\n")
    assert response.json()["detail"] == "Certificate is uploaded.", (
        "Ошибка в detail, пришло - "
        + str(response.json()["detail"])
        + " ожидалось - Certificate is uploaded."
    )
    f.write("checkSsl. пост ручка на создание ssl. detail. 2/2 - OK" + "\n")

    checkProtections(
        host,
        domain=domen,
        ssl_type="custom",
        certificate=[host.sert()["fingerprint"], "done"],
    )
    checkProtections(host, domain=sub_domen)

    response = requests.delete(
        host + "/api/protection/v1/" + str(resource_id) + "/ssl/" + str(domen_id),
        headers=auth(access_token),
    )
    assert response.status_code == 204, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 204"
    )
    f.write("checkSsl. делит ручка на удаление ssl. статус код. 1/1 - OK" + "\n")
    checkProtections(host, domain=domen)
    checkProtections(host, domain=sub_domen)


@pytest.mark.skip(reason="no way of currently testing this")
def test_ssl(host, sert, getdomain, getmirror):
    checkSsl(host, sert, getdomain, domain_id, getmirror)
    checkSsl(host, sert, getmirror, mirror_id, getdomain)


def test_metadata(host, getdomain, getmirror):
    response = requests.get(
        host + "/api/protection/v1/meta/country_code/", {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_metadata. гет ручка на получение стран. статус код. 1/3 - OK" + "\n")
    assert len(response.json()) == 193, (
        "количество стран: "
        + str(len(response.json()))
        + " не соответствует ожидаемому: 193"
    )
    f.write(
        "test_metadata. гет ручка на получение стран. количество стран. 2/3 - OK" + "\n"
    )
    assert response.json() == countries.CONTRIES_LIST, (
        "список пришедших стран: "
        + response.json()
        + " не соответствует ожидаемому: "
        + countries.CONTRIES_LIST
    )
    f.write(
        "test_metadata. гет ручка на получение стран. список стран. 3/3 - OK" + "\n"
    )

    response = requests.get(
        host + "/api/protection/v1/meta/vars/", {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_metadata. гет ручка на получение vars. статус код. 1/2 - OK" + "\n")
    assert response.json()["dns_txt_key"] == "sc-domain-verification", (
        "ошибка в dns_txt_key, пришло - "
        + str(response.json()["dns_txt_key"])
        + " ожидалось - sc-domain-verification"
    )
    f.write("test_metadata. гет ручка на получение vars. dns_txt_key. 2/2 - OK" + "\n")

    response = requests.get(
        host + "/api/protection/v1/meta/domain_available/",
        {"url": getdomain},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_metadata. гет ручка на получение domain_available. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["is_not_available"][0] == getdomain, (
        "ошибка в is_not_available, пришло - "
        + str(response.json()["is_not_available"][0])
        + " ожидалось - "
        + getdomain
    )
    f.write(
        "test_metadata. гет ручка на получение domain_available. is_not_available. 2/3 - OK"
        + "\n"
    )
    assert response.json()["is_available"] == [], (
        "ошибка в is_available, пришло - " + str(response.json()["is_available"])
    )
    f.write(
        "test_metadata. гет ручка на получение domain_available. is_available. 3/3 - OK"
        + "\n"
    )

    response = requests.get(
        host + "/api/protection/v1/meta/domain_available/",
        {"url": getmirror},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_metadata. гет ручка на получение domain_available. статус код. 1/3 - OK"
        + "\n"
    )
    assert response.json()["is_not_available"][0] == getmirror, (
        "ошибка в is_not_available, пришло - "
        + str(response.json()["is_not_available"][0])
        + " ожидалось - "
        + getmirror
    )
    f.write(
        "test_metadata. гет ручка на получение domain_available. is_not_available. 2/3 - OK"
        + "\n"
    )
    assert response.json()["is_available"] == [], (
        "ошибка в is_available, пришло - " + str(response.json()["is_available"])
    )
    f.write(
        "test_metadata. гет ручка на получение domain_available. is_available. 3/3 - OK"
        + "\n"
    )


def checkResourses(host, getdomain, getmirror, waf_controller=False, botshield=False):
    response = requests.get(host + "/api/resource/v1/", {}, headers=auth(access_token))
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "checkResourses. гет ручка на получение ресурсов. статус код. 1/1 - OK" + "\n"
    )
    # f.write('\n' + str(response.json()) + '\n')
    for i in range(len(response.json()["items"]) - 1):
        # assert len(response.json()["items"]) ==0
        if (
            response.json()["items"][i]["domains"][0]["url"] == getdomain
            or response.json()["items"][i]["domains"][0]["url"] == getmirror
        ):
            if "botshield" in response.json()["items"][i]["meta"]["services"]:
                assert (
                    response.json()["items"][i]["meta"]["services"]["botshield"]
                    == botshield
                ), (
                    "ошибка в botshield, пришло - "
                    + str(response.json()["items"][i]["meta"]["services"]["botshield"])
                    + " ожидалось - "
                    + str(botshield)
                )
                f.write(
                    "checkResourses. гет ручка на получение ресурсов. botshield. 1/1 - OK"
                    + "\n"
                )
            if "waf" in response.json()["items"][i]["meta"]["services"]:
                assert (
                    response.json()["items"][i]["meta"]["services"]["waf"]
                    == waf_controller
                ), (
                    "ошибка в waf, пришло - "
                    + str(response.json()["items"][i]["meta"]["services"]["waf"])
                    + " ожидалось - "
                    + str(waf_controller)
                )
                f.write(
                    "checkResourses. гет ручка на получение ресурсов. waf. 1/1 - OK"
                    + "\n"
                )

    # теребим ресурс, а в нем домены
    response = requests.get(
        host + "/api/resource/v1/" + str(resource_id), {}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    if "botshield" in response.json()["meta"]["services"]:
        assert response.json()["meta"]["services"]["botshield"] == botshield, (
            "ошибка в botshield, пришло - "
            + str(response.json()["meta"]["services"]["botshield"])
            + " ожидалось - "
            + str(botshield)
        )
        f.write(
            "checkResourses. гет ручка на получение ресурсов. botshield. 1/1 - OK"
            + "\n"
        )
    if "waf" in response.json()["meta"]["services"]:
        assert response.json()["meta"]["services"]["waf"] == waf_controller, (
            "ошибка в waf, пришло - "
            + str(response.json()["meta"]["services"]["waf"])
            + " ожидалось - "
            + str(waf_controller)
        )
        f.write("checkResourses. гет ручка на получение ресурсов. waf. 1/1 - OK" + "\n")


def test_botShield(host, getdomain, getmirror):
    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/bot-shield/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_botShield. гет ручка на получение bot-shield. статус код. 1/2 - OK" + "\n"
    )
    assert response.json()["is_enabled"] == False, (
        "ошибка в is_enabled, пришло - "
        + str(response.json()["is_enabled"])
        + " ожидалось - False"
    )
    f.write(
        "test_botShield. гет ручка на получение bot-shield. is_enabled. 2/2 - OK" + "\n"
    )
    checkProtections(host)
    checkResourses(host, getdomain, getmirror)

    response = requests.put(
        host + "/api/protection/v1/" + str(resource_id) + "/bot-shield/",
        json={"is_enabled": True},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_botShield. put ручка на получение bot-shield. статус код. 1/2 - OK" + "\n"
    )
    assert response.json()["is_enabled"] == True, (
        "ошибка в is_enabled, пришло - "
        + str(response.json()["is_enabled"])
        + " ожидалось - True"
    )
    f.write(
        "test_botShield. put ручка на получение bot-shield. is_enabled. 2/2 - OK" + "\n"
    )

    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/bot-shield/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_botShield. гет ручка на получение bot-shield. статус код. 1/2 - OK" + "\n"
    )
    assert response.json()["is_enabled"] == True, (
        "ошибка в is_enabled, пришло - "
        + str(response.json()["is_enabled"])
        + " ожидалось - True"
    )
    f.write(
        "test_botShield. гет ручка на получение bot-shield. is_enabled. 2/2 - OK" + "\n"
    )

    checkProtections(host, botshield=True)
    checkResourses(host, getdomain, getmirror, botshield=True)

    response = requests.put(
        host + "/api/protection/v1/" + str(resource_id) + "/bot-shield/",
        json={"is_enabled": False},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_botShield. put ручка на получение bot-shield. статус код. 1/2 - OK" + "\n"
    )
    assert response.json()["is_enabled"] == False, (
        "Ошибка в is_enabled, пришло - "
        + str(response.json()["is_enabled"])
        + " ожидалось - False"
    )
    f.write(
        "test_botShield. put ручка на получение bot-shield. is_enabled. 2/2 - OK" + "\n"
    )

    response = requests.get(
        host + "/api/protection/v1/" + str(resource_id) + "/bot-shield/",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_botShield. гет ручка на получение bot-shield. статус код. 1/2 - OK" + "\n"
    )
    assert response.json()["is_enabled"] == False, (
        "ошибка в is_enabled, пришло - "
        + str(response.json()["is_enabled"])
        + " ожидалось - False"
    )
    f.write(
        "test_botShield. гет ручка на получение bot-shield. is_enabled. 2/2 - OK" + "\n"
    )

    checkProtections(host, botshield=False)
    checkResourses(host, getdomain, getmirror, botshield=False)


def test_resourceAudit(host, stable_res_id, stable_dom_id):
    # просканили домен в ресурсах

    response = requests.get(
        host + "/api/resource/v1/audit/" + str(stable_res_id) + "/audits",
        {},
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    assert response.json()["items"] != [], (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - []"
    )

    response = requests.post(
        host + "/api/resource/v1/audit/",
        {},
        {"domain_id": stable_dom_id},
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )

    assert response.json()["id"] != "", (
        "ошибка в id, пришло - " + str(response.json()["id"]) + " ожидалось - "
    )
    audit_id = response.json()["id"]

    response = requests.get(
        host + "/api/resource/v1/audit/",
        {"audit_id": audit_id},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    assert str(response.json()["domain_id"]) == stable_dom_id, (
        "ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(stable_dom_id)
    )
    assert response.json()["created_at"] != "", (
        "ошибка в created_at, пришло - "
        + str(response.json()["created_at"])
        + " ожидалось - '' "
    )
    assert "domains" in response.json(), "domains не найден"
    assert "emails" in response.json(), "emails не найден"
    assert "certificate" in response.json(), "certificate не найден"
    assert "servers" in response.json(), "servers не найден"

    response = requests.get(
        host + "/api/resource/v1/audit/" + str(stable_res_id) + "/audits",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    assert len(response.json()["items"]) == response.json()["total_count"], (
        "ошибка в items, пришло - "
        + str(len(response.json()["items"]))
        + " ожидалось - "
        + str(response.json()["total_count"])
    )
    assert str(response.json()["items"][0]["domain_id"]) == stable_dom_id, (
        "ошибка в domain_id, пришло - "
        + str(response.json()["items"][0]["domain_id"])
        + " ожидалось - "
        + str(domain_id)
    )
    assert response.json()["items"][0]["created_at"] != "", (
        "ошибка в created_at, пришло - "
        + str(response.json()["items"][0]["created_at"])
        + " ожидалось - '' "
    )
    assert "domains" in response.json()["items"][0], "domains не найден"
    assert "emails" in response.json()["items"][0], "emails не найден"
    assert "certificate" in response.json()["items"][0], " certificate. не найден"
    assert "servers" in response.json()["items"][0], "servers не найден"


def test_scanguardAudit(host, stable_res_id, stable_dom_id):
    # просканили домен в ресурсах

    response = requests.get(
        host + "/api/scanguard/v1/audit/" + str(stable_res_id) + "/audits",
        {},
        headers=auth(access_token),
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    assert response.json()["items"] != [], (
        "Ошибка в items, пришло - " + str(response.json()["items"]) + " ожидалось - []"
    )

    response = requests.post(
        host + "/api/scanguard/v1/audit/",
        {},
        {"domain_id": stable_dom_id},
        headers=auth(access_token),
    )
    assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 201"
    )

    assert response.json()["id"] != "", (
        "ошибка в id, пришло - " + str(response.json()["id"]) + " ожидалось - "
    )
    audit_id = response.json()["id"]

    response = requests.get(
        host + "/api/scanguard/v1/audit/",
        {"audit_id": audit_id},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    assert response.json()["domain_id"] == stable_dom_id, (
        "ошибка в domain_id, пришло - "
        + str(response.json()["domain_id"])
        + " ожидалось - "
        + str(stable_dom_id)
    )
    assert response.json()["created_at"] != "", (
        "ошибка в created_at, пришло - "
        + response.json()["created_at"]
        + " ожидалось - '' "
    )
    assert "domains" in response.json(), "domains не найден"
    assert "emails" in response.json(), "emails не найден"
    assert "certificate" in response.json(), "certificate не найден"
    assert "servers" in response.json(), "servers не найден"

    response = requests.get(
        host + "/api/scanguard/v1/audit/" + str(stable_res_id) + "/audits",
        {},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    assert len(response.json()["items"]) == response.json()["total_count"], (
        "ошибка в items, пришло - "
        + str(len(response.json()["items"]))
        + " ожидалось - "
        + str(response.json()["total_count"])
    )
    assert response.json()["items"][0]["domain_id"] == stable_dom_id, (
        "ошибка в domain_id, пришло - "
        + str(response.json()["items"][0]["domain_id"])
        + " ожидалось - "
        + str(domain_id)
    )
    assert response.json()["items"][0]["created_at"] != "", (
        "ошибка в created_at, пришло - "
        + str(response.json()["items"][0]["created_at"])
        + " ожидалось - '' "
    )
    assert "domains" in response.json()["items"][0], "domains не найден"
    assert "emails" in response.json()["items"][0], "emails не найден"
    assert "certificate" in response.json()["items"][0], " certificate. не найден"
    assert "servers" in response.json()["items"][0], "servers не найден"


def checkStatictic(host, json):
    response = requests.post(
        host + "/api/protection/v1/statistics/bandwidth/",
        {},
        json,
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )

    assert response.json()["domain_ids"] == json["domain_ids"], (
        "Ошибка в domain_ids, пришло - "
        + str(response.json()["domain_ids"])
        + " ожидалось - "
        + str(json["domain_ids"])
    )

    assert formatTimeToSeconds(response.json()["date_start"]) == formatTimeToSeconds(
        json["date_start"]
    ), (
        "Ошибка в date_start, пришло - "
        + str(formatTimeToSeconds(response.json()["date_start"]))
        + " ожидалось - "
        + str(formatTimeToSeconds(json["date_start"]))
    )

    assert formatTimeToSeconds(response.json()["date_end"]) == formatTimeToSeconds(
        json["date_end"]
    ), (
        "Ошибка в date_end, пришло - "
        + str(response.json()["date_end"])
        + " ожидалось - "
        + str(json["date_end"])
    )

    assert response.json()["step"] == json["step"], (
        "Ошибка в step, пришло - "
        + str(response.json()["step"])
        + " ожидалось - "
        + str(json["step"])
    )

    assert response.json()["count"] != 0, "Ошибка в count, поле равно 0"

    assert response.json()["ptl95"] != "", "Ошибка в ptl95, поле пустое"
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. ptl95. 7/19 - OK"
        + "\n"
    )
    assert response.json()["dirty_in_traffic"]["traffic"] != [], (
        "Ошибка в dirty_in_traffic->traffic, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. dirty_in_traffic->traffic. 8/19 - OK"
        + "\n"
    )
    assert response.json()["dirty_in_traffic"]["min"] != "", (
        "Ошибка в dirty_in_traffic->min, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. dirty_in_traffic->min. 9/19 - OK"
        + "\n"
    )
    assert response.json()["dirty_in_traffic"]["avg"] != "", (
        "Ошибка в dirty_in_traffic->avg, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. dirty_in_traffic->avg. 10/19 - OK"
        + "\n"
    )
    assert response.json()["dirty_in_traffic"]["max"] != "", (
        "Ошибка в dirty_in_traffic->max, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. dirty_in_traffic->max. 11/19 - OK"
        + "\n"
    )
    assert response.json()["filter_in_traffic"]["traffic"] != [], (
        "Ошибка в filter_in_traffic->traffic, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. filter_in_traffic->traffic. 12/19 - OK"
        + "\n"
    )
    assert response.json()["filter_in_traffic"]["min"] != "", (
        "Ошибка в filter_in_traffic->min, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. filter_in_traffic->min. 13/19 - OK"
        + "\n"
    )
    assert response.json()["filter_in_traffic"]["avg"] != "", (
        "Ошибка в filter_in_traffic->avg, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. filter_in_traffic->avg. 14/19 - OK"
        + "\n"
    )
    assert response.json()["filter_in_traffic"]["max"] != "", (
        "Ошибка в filter_in_traffic->max, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. filter_in_traffic->max. 15/19 - OK"
        + "\n"
    )
    assert response.json()["out_traffic"]["traffic"] != [], (
        "Ошибка в out_traffic->traffic, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. out_traffic->traffic. 16/19 - OK"
        + "\n"
    )
    assert response.json()["out_traffic"]["min"] != "", (
        "Ошибка в out_traffic->min, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. out_traffic->min. 17/19 - OK"
        + "\n"
    )
    assert response.json()["out_traffic"]["avg"] != "", (
        "Ошибка в out_traffic->avg, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. out_traffic->avg. 18/19 - OK"
        + "\n"
    )
    assert response.json()["out_traffic"]["max"] != "", (
        "Ошибка в out_traffic->max, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics bandwidth. out_traffic->max. 19/19 - OK"
        + "\n"
    )

    response = requests.post(
        host + "/api/protection/v1/statistics/request-count/",
        {},
        json,
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. статус код. 1/14 - OK"
        + "\n"
    )
    assert response.json()["domain_ids"] == json["domain_ids"], (
        "Ошибка в domain_ids, пришло - "
        + str(response.json()["domain_ids"])
        + " ожидалось - "
        + str(json["domain_ids"])
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. domain_ids. 2/14 - OK"
        + "\n"
    )
    assert formatTimeToSeconds(response.json()["date_start"]) == formatTimeToSeconds(
        json["date_start"]
    ), (
        "Ошибка в date_start, пришло - "
        + str(formatTimeToSeconds(response.json()["date_start"]))
        + " ожидалось - "
        + str(formatTimeToSeconds(json["date_start"]))
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. date_start. 3/14 - OK"
        + "\n"
    )
    assert formatTimeToSeconds(response.json()["date_end"]) == formatTimeToSeconds(
        json["date_end"]
    ), (
        "Ошибка в date_end, пришло - "
        + str(response.json()["date_end"])
        + " ожидалось - "
        + str(json["date_end"])
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. date_end. 4/14 - OK"
        + "\n"
    )
    assert response.json()["step"] == json["step"], (
        "Ошибка в step, пришло - "
        + str(response.json()["step"])
        + " ожидалось - "
        + str(json["step"])
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. step. 5/14 - OK"
        + "\n"
    )
    assert response.json()["count"] != 0, "Ошибка в count, поле равно 0"
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. count. 6/14 - OK"
        + "\n"
    )
    assert response.json()["dirty_requests"]["requests"] != [], (
        "Ошибка в dirty_requests->requests, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. dirty_requests->requests. 7/14 - OK"
        + "\n"
    )
    assert response.json()["dirty_requests"]["min"] != "", (
        "Ошибка в dirty_requests->min, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. dirty_requests->min. 8/14 - OK"
        + "\n"
    )
    assert response.json()["dirty_requests"]["avg"] != "", (
        "Ошибка в dirty_requests->avg, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. dirty_requests->avg. 9/14 - OK"
        + "\n"
    )
    assert response.json()["dirty_requests"]["max"] != "", (
        "Ошибка в dirty_requests->max, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. dirty_requests->max. 10/14 - OK"
        + "\n"
    )
    assert response.json()["filter_requests"]["requests"] != [], (
        "Ошибка в filter_requests->requests, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. filter_requests->requests. 11/14 - OK"
        + "\n"
    )
    assert response.json()["filter_requests"]["min"] != "", (
        "Ошибка в filter_requests->min, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. filter_requests->min. 12/14 - OK"
        + "\n"
    )
    assert response.json()["filter_requests"]["avg"] != "", (
        "Ошибка в filter_requests->avg, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. filter_requests->avg. 13/14 - OK"
        + "\n"
    )
    assert response.json()["filter_requests"]["max"] != "", (
        "Ошибка в filter_requests->max, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics request-count. filter_requests->max. 14/14 - OK"
        + "\n"
    )

    response = requests.post(
        host + "/api/protection/v1/statistics/response-codes/",
        {},
        json,
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. статус код. 1/22 - OK"
        + "\n"
    )
    assert response.json()["domain_ids"] == json["domain_ids"], (
        "Ошибка в domain_ids, пришло - "
        + str(response.json()["domain_ids"])
        + " ожидалось - "
        + str(json["domain_ids"])
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. domain_ids. 2/22 - OK"
        + "\n"
    )
    assert formatTimeToSeconds(response.json()["date_start"]) == formatTimeToSeconds(
        json["date_start"]
    ), (
        "Ошибка в date_start, пришло - "
        + str(formatTimeToSeconds(response.json()["date_start"]))
        + " ожидалось - "
        + str(formatTimeToSeconds(json["date_start"]))
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. date_start. 3/22 - OK"
        + "\n"
    )
    assert formatTimeToSeconds(response.json()["date_end"]) == formatTimeToSeconds(
        json["date_end"]
    ), (
        "Ошибка в date_end, пришло - "
        + str(formatTimeToSeconds(response.json()["date_end"]))
        + " ожидалось - "
        + str(formatTimeToSeconds(json["date_end"]))
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. date_end. 4/22 - OK"
        + "\n"
    )
    assert response.json()["step"] == json["step"], (
        "Ошибка в step, пришло - "
        + str(response.json()["step"])
        + " ожидалось - "
        + str(json["step"])
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. step. 5/22 - OK"
        + "\n"
    )
    assert response.json()["count"] != 0, "Ошибка в count, поле равно 0"
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. count. 6/22 - OK"
        + "\n"
    )
    assert response.json()["responses_2xx"]["responses"] != [], (
        "Ошибка в responses_2xx->responses, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_2xx->responses. 7/22 - OK"
        + "\n"
    )
    assert response.json()["responses_2xx"]["min"] != "", (
        "Ошибка в responses_2xx->min, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_2xx->min. 8/22 - OK"
        + "\n"
    )
    assert response.json()["responses_2xx"]["avg"] != "", (
        "Ошибка в responses_2xx->avg, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_2xx->avg. 9/22 - OK"
        + "\n"
    )
    assert response.json()["responses_2xx"]["max"] != "", (
        "ListItemIcon в responses_2xx->max, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_2xx->max. 10/22 - OK"
        + "\n"
    )
    assert response.json()["responses_3xx"]["responses"] != [], (
        "Ошибка в responses_3xx->responses, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_3xx->responses. 11/22 - OK"
        + "\n"
    )
    assert response.json()["responses_3xx"]["min"] != "", (
        "Ошибка в responses_3xx->min, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_3xx->min. 12/22 - OK"
        + "\n"
    )
    assert response.json()["responses_3xx"]["avg"] != "", (
        "Ошибка в responses_3xx->avg, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_3xx->avg. 13/22 - OK"
        + "\n"
    )
    assert response.json()["responses_3xx"]["max"] != "", (
        "Ошибка в responses_3xx->max, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_3xx->max. 14/22 - OK"
        + "\n"
    )
    assert response.json()["responses_4xx"]["responses"] != [], (
        "Ошибка в responses_4xx->responses, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_4xx->responses. 15/22 - OK"
        + "\n"
    )
    assert response.json()["responses_4xx"]["min"] != "", (
        "Ошибка в responses_4xx->min, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_4xx->min. 16/22 - OK"
        + "\n"
    )
    assert response.json()["responses_4xx"]["avg"] != "", (
        "Ошибка в responses_4xx->avg, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_4xx->avg. 17/22 - OK"
        + "\n"
    )
    assert response.json()["responses_4xx"]["max"] != "", (
        "Ошибка в responses_4xx->max, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_4xx->max. 18/22 - OK"
        + "\n"
    )
    assert response.json()["responses_5xx"]["responses"] != [], (
        "Ошибка в responses_5xx->responses, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_5xx->responses. 19/22 - OK"
        + "\n"
    )
    assert response.json()["responses_5xx"]["min"] != "", (
        "Ошибка в responses_5xx->min, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_5xx->min. 20/22 - OK"
        + "\n"
    )
    assert response.json()["responses_5xx"]["avg"] != "", (
        "Ошибка в responses_5xx->avg, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_5xx->avg. 21/22 - OK"
        + "\n"
    )
    assert response.json()["responses_5xx"]["max"] != "", (
        "Ошибка в responses_5xx->max, поле пустое"
    )
    f.write(
        "test_statictic. post ручка на получение  statistics response-codes. responses_5xx->max. 22/22 - OK"
        + "\n"
    )

    response = requests.post(
        host + "/api/protection/v1/statistics/geo/",
        {},
        json,
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(response.url)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось - 200"
    )
    f.write("test_statictic. post ручка на получение  statistics geo. 1/5 - OK" + "\n")
    assert response.json()["domain_ids"] == json["domain_ids"], (
        "Ошибка в domain_ids, пришло - "
        + str(response.json()["domain_ids"])
        + " ожидалось - "
        + str(json["domain_ids"])
    )
    f.write(
        "test_statictic. post ручка на получение  statistics geo. domain_ids. 2/5 - OK"
        + "\n"
    )
    assert formatTimeToSeconds(response.json()["date_start"]) == formatTimeToSeconds(
        json["date_start"]
    ), (
        "Ошибка в date_start, пришло - "
        + str(formatTimeToSeconds(response.json()["date_start"]))
        + " ожидалось - "
        + str(formatTimeToSeconds(json["date_start"]))
    )
    f.write(
        "test_statictic. post ручка на получение  statistics geo. date_start. 3/5 - OK"
        + "\n"
    )
    assert formatTimeToSeconds(response.json()["date_end"]) == formatTimeToSeconds(
        json["date_end"]
    ), (
        "Ошибка в date_end, пришло - "
        + str(formatTimeToSeconds(response.json()["date_end"]))
        + " ожидалось - "
        + str(formatTimeToSeconds(json["date_end"]))
    )
    f.write(
        "test_statictic. post ручка на получение  statistics geo. date_end. 4/5 - OK"
        + "\n"
    )

    arr = []
    for key in response.json()["geo_requests"]:
        arr.append(key)

    assert arr.sort() == countries.countries_codes().sort(), (
        "Ошибка в countries_codes, пришло - "
        + str(arr.sort())
        + " ожидалось - "
        + str(countries.countries_codes().sort())
    )
    f.write(
        "test_statictic. post ручка на получение  statistics geo. countries_codes. 5/5 - OK"
        + "\n"
    )


def test_statistics(host):
    body = {
        "domain_ids": [domain_id],
        "step": 15,
        "date_start": "2024-08-26T13:41:07.611Z",
        "date_end": "2024-09-02T13:41:07.611Z",
    }
    checkStatictic(host, body)

    body = {
        "domain_ids": [mirror_id],
        "step": 20,
        "date_start": "2024-02-15T13:41:07.611Z",
        "date_end": "2024-03-21T13:42:09.611Z",
    }
    checkStatictic(host, body)

    body = {
        "domain_ids": [domain_id, mirror_id],
        "step": 30,
        "date_start": "2024-04-26T13:11:01.611Z",
        "date_end": "2024-05-02T15:21:07.611Z",
    }
    checkStatictic(host, body)


@pytest.fixture
def getResource(host):
    response = requests.get(
        host + "/api/resource/v1/",
        {"limit": 60, "offset": 0},
        headers=auth(access_token),
    )
    return response.json()["items"]


@pytest.fixture
def getProtection(host):
    response = requests.get(
        host + "/api/protection/v1/",
        {"limit": 60, "offset": 0},
        headers=auth(access_token),
    )
    return response.json()["items"]


@pytest.mark.parametrize("limit,offset", [(1, 0), (3, 2), (10, 0), (5, 0), (5, 5)])
def test_limitOffset(host, limit, offset, getResource, getProtection):
    response = requests.get(
        host + "/api/resource/v1/",
        {"limit": limit, "offset": offset},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    f.write("test_limitOffset. get ручка на ресурсы. статус код. 1/3 - OK" + "\n")

    reflist = []
    for i in range(offset, limit + offset):
        reflist.append(getResource[i])
    assert len(response.json()["items"]) == limit, (
        "Ошибка в длине items, пришло - "
        + str(len(response.json()["items"]))
        + "  ожидалось - "
        + str(limit)
    )
    f.write("test_limitOffset. get ручка на ресурсы. items. 2/3 - OK" + "\n")
    assert "total_count" in response.json(), "total_count не найден"
    f.write("test_limitOffset. get ручка на ресурсы. total_count. 3/3 - OK" + "\n")
    # раскомментить когда починят сортировку
    # assert reflist == response.json()["items"], "Ошибка в items, пришло - " +str(response.json()["items"]) + "  ожидалось - " +str(reflist)
    # f.write("test_limitOffset. get ручка на ресурсы. items. 2/2 - OK" + '\n')

    response = requests.get(
        host + "/api/protection/v1/",
        {"limit": limit, "offset": offset},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    f.write("test_limitOffset. get ручка на протекшн. статус код. 1/3 - OK" + "\n")

    reflist = []
    for i in range(offset, limit + offset):
        reflist.append(getProtection[i])

    assert len(response.json()["items"]) == limit, (
        "Ошибка в длине items, пришло - "
        + str(len(response.json()["items"]))
        + "  ожидалось - "
        + str(limit)
    )
    f.write("test_limitOffset. get ручка на протекшн. items. 2/3 - OK" + "\n")
    assert "total_count" in response.json(), "total_count не найден"
    f.write("test_limitOffset. get ручка на протекшн. total_count. 3/3 - OK" + "\n")

    # раскомментить когда починят сортировку
    # assert reflist == response.json()["items"], "Ошибка в items, пришло - " +str(response.json()["items"]) + "  ожидалось - " +str(reflist)
    # f.write("test_limitOffset. get ручка на протекшн. items. 2/2 - OK" + '\n')


@pytest.mark.parametrize("url", ["/api/resource/v1/", "/api/protection/v1/"])
def test_filter(host, getdomain, url):
    response = requests.get(
        host + url,
        {
            #    "domain": (f"%,{getdomain},%")
            "domain": (getdomain)
        },
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    f.write("test_sort. get ручка. статус код. 1/3 - OK" + "\n")
    assert response.json()["total_count"] >= 1, (
        "Ошибка в total_count, пришло - "
        + str(response.json()["total_count"])
        + "  ожидалось - >=1"
    )
    f.write("test_sort. get ручка. total_count. 2/3 - OK" + "\n")
    for i in range(len(response.json()["items"])):
        anb = response.json()["items"][i]["id"] == resource_id
        if anb == True:
            assert response.json()["items"][i]["id"] == resource_id, (
                "Ошибка в resource_id, пришло - "
                + str(response.json()["items"][i]["id"])
                + "  ожидалось - "
                + str(resource_id)
            )
            f.write("test_sort. get ручка. id. 3/3 - OK" + "\n")
            for j in range(len(response.json()["items"][i]["domains"])):
                anb = response.json()["items"][i]["domains"][j]["url"] == getdomain
                if anb == True:
                    assert anb == True, "Ошибка, домен не найден "
                    break
            break
    assert anb == True, "ресурс не найден"


# поломано, ждем SCPL-841
@pytest.mark.parametrize(
    "domain_status, status, url, ver_name",
    [
        ("success", "enabled", "/api/protection/v1/", "verified_status"),
        ("awaited", "enabled", "/api/protection/v1/", "verified_status"),
        ("invalid", "enabled", "/api/protection/v1/", "verified_status"),
    ],
)
def test_sortProtection(host, domain_status, status, url, ver_name):
    response = requests.get(
        host + url,
        {"domain_status": domain_status, "status": status},
        headers=auth(access_token),
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    f.write("test_sort. get ручка. статус код. 1/1 - OK" + "\n")

    for i in range(len(response.json()["items"])):
        assert response.json()["items"][i]["status"] == status, (
            "Ошибка в status, пришло - "
            + str(response.json()["items"][i]["status"])
            + "  ожидалось - "
            + str(status)
        )
        f.write("test_sort. get ручка. status. 1/2 - OK" + "\n")
        for j in range(len(response.json()["items"][i]["domains"])):
            anb = response.json()["items"][i]["domains"][j][ver_name] == domain_status
            if anb == True:
                break
        assert anb == True, (
            "Ошибка в "
            + ver_name
            + ", пришло - "
            + str(response.json()["items"][i]["domains"][j][ver_name])
            + "  ожидалось - "
            + str(domain_status)
        )
        f.write("test_sort. get ручка. " + ver_name + ". 2/2 - OK" + "\n")


@pytest.mark.parametrize("url", [("/api/protection/v1/")])
def test_sortDisabled(host, url):
    response = requests.get(
        host + url, {"status": "disabled"}, headers=auth(access_token)
    )
    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "  ожидалось - 200"
    )
    f.write("test_sort. get ручка. статус код. 1/1 - OK" + "\n")

    for i in range(len(response.json()["items"])):
        assert response.json()["items"][i]["status"] == "disabled", (
            "Ошибка в status, пришло - "
            + str(response.json()[i])
            + "  ожидалось - "
            + "disabled"
        )
        f.write("test_sort. get ручка. status. 1/1 - OK" + "\n")

    final_report()
