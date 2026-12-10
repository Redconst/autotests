import pytest
from dotenv import load_dotenv
import os
import time
import requests
import jwt
from api_autotest.api_tests.negative_tests.api_requests.web_protection import WebProtection
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from api_autotest.api_tests.negative_tests.api_requests.headers import Header
from api_autotest.api_tests.negative_tests.api_requests.ssl import Ssl
from api_autotest.api_tests.negative_tests.api_requests.iplist import IpList
from api_autotest.api_tests.negative_tests.api_requests.waf import Waf
from requests_toolbelt.utils import dump
import yadisk
from datetime import datetime
import subprocess
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication


def env_value(*names, default=None):
    for name in names:
        value = os.getenv(name)
        if value not in (None, ""):
            return value
    return default


ENV_ALIASES = {
    "iam_url": "IAM_URL",
    "base_url": "BASE_URL",
    "p_url": "P_URL",
    "user_login": "USER_LOGIN",
    "user_password": "USER_PASSWORD",
    "admin_url": "ADMIN_URL",
    "admin_user_login": "ADMIN_USER_LOGIN",
    "admin_user_password": "ADMIN_USER_PASSWORD",
    "frontend_url": "FRONTEND_URL",
    "side_user_login": "SIDE_USER_LOGIN",
    "side_user_password": "SIDE_USER_PASSWORD",
    "allowed_subnets": "ALLOWED_SUBNETS",
    "stable_res_id": "STABLE_RES_ID",
    "stable_dom_id": "STABLE_DOM_ID",
    "do_not_touch_resource": "DO_NOT_TOUCH_RESOURCE",
    "admin_user_uuid": "ADMIN_USER_UUID",
    "common_user_uuid": "COMMON_USER_UUID",
}

# current_environment = os.getenv('envy', 'preprod')
# load_dotenv(f'.env.{current_environment}')
# if current_environment == 'prod':
#    load_dotenv('api_tests\.env.preprod')
# else:
#    load_dotenv('api_tests\.env.preprod')



#load_dotenv("api_tests\.env.preprod")


def _load_environment_file():
    environment = env_value("ENVIRONMENT", "envy", default="preprod")
    env_path = f".env.{environment}"
    if os.path.exists(env_path):
        load_dotenv(env_path, override=False)


def _is_enabled(value):
    return str(value).strip().lower() in {"1", "true", "yes", "on"}


_load_environment_file()

for lower_name, upper_name in ENV_ALIASES.items():
    upper_value = os.getenv(upper_name)
    lower_value = os.getenv(lower_name)
    if lower_value in (None, "") and upper_value not in (None, ""):
        os.environ[lower_name] = upper_value
    if upper_value in (None, "") and lower_value not in (None, ""):
        os.environ[upper_name] = lower_value

PASS_API = env_value("PASS_API")
ONPREM_API = env_value("ONPREM_API")
onprem_user = [
    env_value("ONPREM_USER_LOGIN"),
    env_value("ONPREM_USER_PASSWORD"),
]
customSert = {
    "certificate": env_value("CUSTOM_CERTIFICATE"),
    "private_key": env_value("CUSTOM_PRIVATE_KEY"),
    "fingerprint": env_value("CUSTOM_FINGERPRINT"),
}

domain = env_value("TEST_DOMAIN")
mirror = env_value("TEST_MIRROR")


@pytest.fixture(scope="session")
def iam_url():
    return env_value("iam_url", "IAM_URL")


@pytest.fixture(scope="session")
def host():
    return env_value("base_url", "BASE_URL")

@pytest.fixture(scope="session")
def host_p():
    return env_value("p_url", "P_URL")

@pytest.fixture(scope="session")
def login():
    return {
        "login": env_value("user_login", "USER_LOGIN"),
        "password": env_value("user_password", "USER_PASSWORD"),
    }


@pytest.fixture(scope="session")
def admin_host():
    return env_value("admin_url", "ADMIN_URL")


@pytest.fixture(scope="session")
def admin_user():
    return [
        env_value("admin_user_login", "ADMIN_USER_LOGIN"),
        env_value("admin_user_password", "ADMIN_USER_PASSWORD"),
    ]


@pytest.fixture(scope="session")
def frontend_host():
    return env_value("frontend_url", "FRONTEND_URL")


@pytest.fixture(scope="session")
def getdomain():
    return domain


@pytest.fixture(scope="session")
def getmirror():
    return mirror


@pytest.fixture(scope="session")
def sert():
    return customSert


@pytest.fixture(scope="session")
def stable_res_id():
    return env_value("stable_res_id", "STABLE_RES_ID")


@pytest.fixture(scope="session")
def stable_dom_id():
    return env_value("stable_dom_id", "STABLE_DOM_ID")


@pytest.fixture(scope="session")
def do_not_touch_resource():
    return env_value("do_not_touch_resource", "DO_NOT_TOUCH_RESOURCE")


@pytest.fixture(scope="session")
def allowed_subnets():
    return env_value("allowed_subnets", "ALLOWED_SUBNETS")


@pytest.fixture(scope="session")
def admin_user_uuid():
    return env_value("admin_user_uuid", "ADMIN_USER_UUID")


@pytest.fixture(scope="session")
def common_user_uuid():
    return env_value("common_user_uuid", "COMMON_USER_UUID")


def _get_common_token(iam):
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": env_value("user_login", "USER_LOGIN"),
            "password": env_value("user_password", "USER_PASSWORD"),
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    return response.json()


class RefreshableToken(dict):
    def __init__(self, iam, refresh_before_expiration_seconds=60):
        self.iam = iam
        self.refresh_before_expiration_seconds = refresh_before_expiration_seconds
        super().__init__(_get_common_token(iam))

    def _access_token_expired(self):
        access_token = super().get("access_token")
        if not access_token:
            return True

        try:
            payload = jwt.decode(
                access_token,
                options={"verify_signature": False, "verify_exp": False},
            )
        except jwt.InvalidTokenError:
            return True

        exp = payload.get("exp")
        if exp is None:
            return False

        try:
            exp = float(exp)
        except (TypeError, ValueError):
            return True

        return time.time() >= exp - self.refresh_before_expiration_seconds

    def refresh_if_expired(self):
        if self._access_token_expired():
            self.clear()
            self.update(_get_common_token(self.iam))

    def __getitem__(self, key):
        if key in {"access_token", "refresh_token"}:
            self.refresh_if_expired()
        return super().__getitem__(key)

    def get(self, key, default=None):
        if key in {"access_token", "refresh_token"}:
            self.refresh_if_expired()
        return super().get(key, default)


@pytest.fixture()
def side_token(iam=None):
    iam = iam or env_value("iam_url", "IAM_URL")
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": env_value("side_user_login", "SIDE_USER_LOGIN"),
            "password": env_value("side_user_password", "SIDE_USER_PASSWORD"),
        },
    )

    assert response.status_code == 200, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + "   ожидалось - 200"
    )
    return response.json()


@pytest.fixture(scope="session")
def common_token(iam=None):
    iam = iam or env_value("iam_url", "IAM_URL")
    return RefreshableToken(iam)


@pytest.fixture()
def create_resource(host, common_token,do_not_touch_resource):
    has_resource=False
    has_protection=False
    is_new_resource = False
    protection = WebProtection(host, common_token["access_token"])
    response = protection.GetAllProtection()
    resource_id = None
    r = response.json()
    #проверяем на наличие протекшона
    try:
        for i in range((r["total_count"])):
            if r["items"][i]["domains"][0]["url"] == do_not_touch_resource:
                resource_id = r["items"][i]["id"]
                has_protection = True
                break
            else:
                continue

    except Exception as e:
        resource_id = None
        has_protection=False
        print(f"error: {e}")

    #если есть протекшон, то и ресурс есть
    if has_protection == False:
        resource = Resource(host, common_token["access_token"])
        response = resource.GetResources()
        r = response.json()
        #проверяем на наличие ресурса
        try:
            for i in range((r["total_count"])):
                if r["items"][i]["domains"][0]["url"] == do_not_touch_resource:
                    resource_id = r["items"][i]["id"]
                    has_resource=True
                    break
                else:
                    continue

        except Exception as e:
            resource_id = None
            has_resource=False
            print(f"error: {e}")


    resource = Resource(host, common_token["access_token"], resource_id=resource_id)

    #если не нашли ресурса,  то  создаем ресурс и протекшон  с 0
    if has_resource == False and has_protection == False:
        is_new_resource = True
        response = resource.PostCreateResource(
            body={
               "name": do_not_touch_resource,
               "domains": [{"url": do_not_touch_resource}],
           }
        )
        assert response.status_code == 201, (
        "Ошибка в статус коде, пришло - "
        + str(response.status_code)
        + str(dump.dump_all(response).decode("utf-8"))
        + " ожидалось -"
        + str(201)
        )

        resource_id = response.json()["id"]

        protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
        )
        response = protection.PostCreateProtection(
        body={
            "geoip_mode": "disabled",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "origins": [
                {
                    "data": "123.123.123.123",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                    }
                ],
            }
        )

    # если есть ресурс без протекшона, то докидываем протекшон
    if has_resource == True and has_protection == False:
        is_new_resource = True

        protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
        )
        response = protection.PostCreateProtection(
        body={
            "geoip_mode": "disabled",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "origins": [
                {
                    "data": "123.123.123.123",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                    }
                ],
            }
        )

    if is_new_resource==False:
        heal(host, common_token,resource_id=resource_id)

    return resource_id

def heal(host,common_token,resource_id):
    #headers
    header = Header(host, common_token["access_token"], resource_id=resource_id)
    response = header.GetHeaders()
    if  response.json() != []:
        try:
            for i in response.json():
                h_id = i["id"]
                header.DeleteHeaders(params={"id": h_id})
        except Exception as e:
            print(e)
    #iplist
    iplist = IpList(host, common_token["access_token"], resource_id=resource_id)
    response= iplist.GetBlackList()
    if response.json() != []:
        try:
            for ip in response.json():
                iplist.DeleteBlackList(params={"iplist_ids": ip["id"]})
        except Exception as e:
            print(e)

    response = iplist.GetWhiteList()
    if response.json() != []:
        try:
            for ip in response.json():
                iplist.DeleteBlackList(params={"iplist_ids": ip["id"]})
        except Exception as e:
            print(e)

    #waf
    waf = Waf(host, common_token["access_token"], resource_id=resource_id)
    body = {
        "ruleset": "waflite",
        "is_enabled": False,
        "lfi": True,
        "rce": True,
        "session": True,
        "cross_site": True,
        "injection_sql": True,
    }
    response = waf.PutUpdateWafControllerInfo(body=body)

    #ssl
    resource = Resource(host, common_token["access_token"], resource_id=resource_id)
    response = resource.GetResource()
    domain_id = response.json()["domains"][0]["id"]

    ssl = Ssl(host, common_token["access_token"], resource_id=resource_id)
    body = {"domain_id": domain_id, "ssl_type": "letsencrypt"}

    response = ssl.PostCreateSsl(body=body)

    #protection
    protection = WebProtection(
        host, common_token["access_token"], resource_id=resource_id
    )
    response = protection.PutUpdateProtection(
        body={
            "geoip_mode": "disabled",
            "redirect_to_https_enabled": True,
            "redirect_from_www_enabled": True,
            "iphash_enabled": True,
            "origins": [
                {
                    "data": "123.123.123.123",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
        }
    )



# --- Настройки Яндекс.Диска ---
YANDEX_DISK_TOKEN = "y0__xDos77eAxjc0Tsg7pP3mRUw9rjV5AdT84YVCTHpQRVwF9Y_66Jq6LGSUA"  # Замените на ваш токен
REMOTE_REPORT_FOLDER = "/reports/"  # Папка на Яндекс.Диске

# Глобальная переменная для хранения пути к локальному отчету
local_report_path = "C:/Users/redconst/PycharmProjects/AutoTests/reports/report.html"
YANDEX_DISK_TOKEN = os.getenv("YANDEX_DISK_TOKEN")
REMOTE_REPORT_FOLDER = os.getenv("REMOTE_REPORT_FOLDER", "/reports/")


def upload_to_yandex_disk(file_path, remote_folder, token):
    """Загружает файл на Яндекс.Диск."""
    try:
        y = yadisk.YaDisk(token=token)

        # Проверяем токен
        if not y.check_token():
            print("Ошибка: Неверный или просроченный токен Яндекс.Диска.")
            return

        # Создаем удаленную папку, если ее нет
        if not y.exists(remote_folder):
            y.mkdir(remote_folder)

        # Определяем полный удаленный путь файла
        remote_file_path = os.path.join(
            remote_folder, os.path.basename(file_path)
        ).replace("\\", "/")

        # Загружаем файл с перезаписью, если существует
        y.upload(file_path, remote_file_path, overwrite=True)
        print(f"\nОтчет успешно загружен на Яндекс.Диск: {remote_file_path}")

    except Exception as e:
        print(f"\nОшибка при загрузке на Яндекс.Диск: {e}")


#@pytest.fixture(scope="session", autouse=True)
@pytest.hookimpl(hookwrapper=True)
def pytest_sessionfinish(session):


    yield
    if not _is_enabled(os.getenv("CI_EXTERNAL_REPORTING_ENABLED", "0")):
        print("External reporting is disabled. Skipping TestIT and Yandex Disk integration.")
        return

    cmd = [
        "testit", "results", "import",
        "--url", os.getenv("TESTIT_URL", "https://team-42dr.testit.software/"),
        "-t", os.getenv("TESTIT_TOKEN", ""),
        "-pi", os.getenv("TESTIT_PROJECT_ID", ""),
        "-ci", os.getenv("TESTIT_CONFIGURATION_ID", ""),
        "-tn", os.getenv("TEST_RUN_NAME", "Test"),
        "-r", "reports/report.xml",
        "-s", ".",
        "-ns", "testit_cli",
        "-cn", os.getenv("TESTIT_CLASSNAME", "pytest"),
    ]

    try:
        subprocess.run(cmd, check=False)
    except FileNotFoundError:
        print("Команда testit не найдена, импорт результатов пропущен.")

    token = YANDEX_DISK_TOKEN
    path = REMOTE_REPORT_FOLDER
    name = f"report{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}"

    url = f"https://cloud-api.yandex.net/v1/disk/resources?path={path}"
    headers = {
        "Authorization": f"OAuth {token}",
        "Content-Type": "application/json",
    }
    params = {"name": name}

    # закомментить  чтобы  отрубить создание  папки

    response = requests.put(url, headers=headers, params=params, timeout=30)
    if response.status_code == 201:
        print("Папка успешно создана!")
    else:
        print(f"Ошибка при создании папки: {response.status_code} - {response.text}")

    # закомментить  чтобы  отрубить  отправку отчета
    print("Тестирование завершено")


    if local_report_path and os.path.exists(local_report_path):

        upload_to_yandex_disk(
            local_report_path, REMOTE_REPORT_FOLDER + name, YANDEX_DISK_TOKEN
        )
