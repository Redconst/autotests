import pytest
from dotenv import load_dotenv
import os
import requests
from negative_tests.api_requests.web_protection import WebProtection
from negative_tests.api_requests.resource import Resource
from requests_toolbelt.utils import dump
import yadisk
from datetime import datetime
import subprocess
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication


PASS_API = "http://10.11.252.15:8001"
ONPREM_API = "https://api-on-prem.solarspace.pro"
onprem_user = ["test-user@example.com", "9SIWbKWrBcosLDKmM6caE51gf"]
customSert = {
    "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSURXVENDQWtHZ0F3SUJBZ0lVQkJncHBvVGxxQ2tGMEVDRGNmN05pWWZVMmhZd0RRWUpLb1pJaHZjTkFRRUwKQlFBd1ZURUxNQWtHQTFVRUJoTUNVbFV4RXpBUkJnTlZCQW9NQ2xGQlZHVnpkQ0JNZEdReEN6QUpCZ05WQkFNTQpBa1ZVTVNRd0lnWUpLb1pJaHZjTkFRa0JGaFZsZG1kMFlYUmhkWEp2ZGtCbmJXRnBiQzVqYjIwd0hoY05NalF3Ck9ERTJNVEV5T0RFMFdoY05NalF3T1RFMU1URXlPREUwV2pCVk1Rc3dDUVlEVlFRR0V3SlNWVEVUTUJFR0ExVUUKQ2d3S1VVRlVaWE4wSUV4MFpERUxNQWtHQTFVRUF3d0NSVlF4SkRBaUJna3Foa2lHOXcwQkNRRVdGV1YyWjNSaApkR0YxY205MlFHZHRZV2xzTG1OdmJUQ0NBU0l3RFFZSktvWklodmNOQVFFQkJRQURnZ0VQQURDQ0FRb0NnZ0VCCkFNeGdTdXB4MlN1TmF6OUc3RUxTd2htWlorMiszTmNDZWM1UDJ0VWJudzNxSGNrclgxZktEaFBoby9GSFVJWDkKNzVBVUQyWVRnaGhmV09zSnhaS24vTHFCSmhoMUVhTGdYQXptUnVtMTVPbGhIUks1amlIMVZhcm5iUmkxUVZjQwpSYmo1TEI2TGREVHJOUUVia3pjNXdwVjJ1SExDVDhOdHNFSFlENU5xWjl4TGVBMTFsbEZOTW8xbUw0T0FGOENnCnRRZ0c4V09ZeHY2WGgyTkMzdWdvSzRMYVNiK2w4T3BFZ2RIMmYyQ0JUbXRSRDlROEd0Q256QjIxSVZraU1zejMKem9TM291b3JFK2JWMkxnQXhFOE40clJmZkszREg2bllVUkhaNGVyQ2pJanIwQjBHUjNQY2RhTXlvZGdxcmFDRQpNaFIzYm1JUTNIdXQycFZIM1V0SkxjRUNBd0VBQWFNaE1COHdIUVlEVlIwT0JCWUVGSlg0NUJRazdTdDFuUmNsCkpoajFhNXY3czdMME1BMEdDU3FHU0liM0RRRUJDd1VBQTRJQkFRQWFxU0s5dzRYT3ZzMCs0Q0QzcVo0RjZ4Ui8KSU1uM2JkNXJ3Q0tmM1lmUGtEWXRjQ0YrdzBvSFZYUzhpUXp6Si81alVSWkhkSkREV3RQUnJMVDFMS1lyTDRvWQp2dG5rVTNYVGFjajhBYXFldmxxTHQxa3VBM2xCYVJYTFBBK04vUk1YbkdDenR0VHU0bTB0ZDdLUktlNHhYdjFECktyYnZJc3RMMlZ6OG5CTllnMERrNDBrL2JXQm00aXQvVUE0dVErOEE5c1lTNEgyY3RPemJKZWVyOEhHVEpnL0MKbVFWN0NDOHZaamMzbDE2RysySE9OcWNycFlwenUrVlRxbHM5cU1zYzZmcEJrcmsydHJOSFhVSTRlcTZ4NDJZagprdjYxeGlLR1JKMlV3aXhacTM3UmVSNWw5Y2o4Tm5KSWdCSkNaWE9BMUNlbVFGVzI2SXV6NjhKb1pVdXQKLS0tLS1FTkQgQ0VSVElGSUNBVEUtLS0tLQo=",
    "private_key": "LS0tLS1CRUdJTiBQUklWQVRFIEtFWS0tLS0tCk1JSUV2UUlCQURBTkJna3Foa2lHOXcwQkFRRUZBQVNDQktjd2dnU2pBZ0VBQW9JQkFRRE1ZRXJxY2RrcmpXcy8KUnV4QzBzSVptV2Z0dnR6WEFubk9UOXJWRzU4TjZoM0pLMTlYeWc0VDRhUHhSMUNGL2UrUUZBOW1FNElZWDFqcgpDY1dTcC95NmdTWVlkUkdpNEZ3TTVrYnB0ZVRwWVIwU3VZNGg5VldxNTIwWXRVRlhBa1c0K1N3ZWkzUTA2elVCCkc1TTNPY0tWZHJoeXdrL0RiYkJCMkErVGFtZmNTM2dOZFpaUlRUS05aaStEZ0JmQW9MVUlCdkZqbU1iK2w0ZGoKUXQ3b0tDdUMya20vcGZEcVJJSFI5bjlnZ1U1clVRL1VQQnJRcDh3ZHRTRlpJakxNOTg2RXQ2THFLeFBtMWRpNApBTVJQRGVLMFgzeXR3eCtwMkZFUjJlSHF3b3lJNjlBZEJrZHozSFdqTXFIWUtxMmdoRElVZDI1aUVOeDdyZHFWClI5MUxTUzNCQWdNQkFBRUNnZ0VBQktpSDRmRUI3VTV0TjE0N1hGNGMrZ2VCL25xWjRuV1p3OC9iZXRLdnJyMkMKZEx5M0FycVVScTBSRC81ZXpHRFU2UWl2a3ZIVFZOZzNnNFB6U0FNaWJWVHpYeDRCVWp5aEk1b2hhZCtqREJRUwpKRDFYWUhUK3BLalExdUdPVDdUeWNRQUFmbE9EMTNLNGpwQWhBWTA5UXAySnJyc09NN1BxSFhLSW5hK1FpRDhWCm92ZlBxckNPQ3BGdXdGdG8yR1hGcDRvV2xkdHdsNVN1anROV2FERm9mTlM4RXRTOCtDKzJ4VEN2Y3VQVjhTQ1gKRDlUb2c4cS9sUHhEZzU4YTNnL3RWTnR2RnEyaUNSaHhYUktYdG1JSE9LYWpJSjE4Q2EvUG5sSEV3cXcxaStKMworMURXSExTUlM4NnZqT01Ndnc3ZC94NnQ3QnQvWXZsRi9JdlJnZGdRMFFLQmdRRDl4WTJPT2tXVVJiV0tMOUpJCnpMWGdLOHVMT2lkcFUyVXJIeUFZeXNMRDhXMktmSkpZK1lYNlhaWE5BMHUvNUhFWG56U3dLUGIwbU9wUXdiK2sKTmJGa3l2UEM0SUI3VVFlU2hIVHRCSVlvYWdGRE4xMXo5L3IzYlRISkJTV2pIenRzSDN4RTJyRUh0MGJIbi9hbQpoa3B4QnhWYUEyUTgyakpRZUZXeXNkbEVNd0tCZ1FET0s3UmxNZ2dHdEQ0K2Y0L2xtNUl6aW1WTzNTZ050VUxUCnRKMlMyN0hwcU9kTVpqUC93RUswN0pad0dEOWtaTExZaG5VZGRBWGdVdHBFZGxZWWp5M3FLWm5EZm1KWHdYdHcKY1hwcWxiYlVRdmRJbUgzYk5wTXE1RkxlN3dzOXltdG56REhLcDhxb2JpdmVCbWFnd0tSdjBsQTY0K0NCSHZoZAp4cmduelFteU93S0JnQWpGUUJ3dlJXSlhlbXU1TldKUXVPUnpmd2hqelNMbHYvUmFrZ2hwVVl2bUZ5d1hIQk81CkkvbEFMTUkySC9NVTJSZkE1OWhDd2k0MzdyazF5UUxLM0VPb2cvNHpOaDJNOGw4TTl1R09LM2pRR1JVU244YzMKUmRReFVPd3FvbDlkMy9iZnE3TFJnQmJOTGNRT2NqN1ZHMU9HdENVMVFzeWJtZXVRRFI0czZWNWpBb0dBSnJRZgpybXVoQkJrc0lqRnlRd2xjZmQ1NlBEN2FPUkNSRmdzdkZaVzJwWVcydmlubGt4cDFxMTlLc29wcXhCNy9VQlNWCndjeTVHYTZVR1F3YUI0eEJjMWNSN1pnNVAvNHJmU1ZnZE1mY1JhYTRvMkUxSjBUc2hiM05MTnExUW9sUWRuRG4KM0FKNTBmcTBzMzZDSDZWcWVTK0RManIvTjE0b0EvcTlNWU9WVVdjQ2dZRUE1cmsrRjBvYlc3ZHZoeTlsZ0t5WQpVRGZWRFpEV1ArQ2svVGtONDdaWU1qaEZiclRrNGh5VjlwV1R1ZW16emFMbGpWdHFKd2hyTnk0Wm52cnk5azA1CjVNcUc2dTZYeEFkZDExMUNVanVIR1dqSjdTTG44VUtGejlWdmZ5Z3YyRHovRTgxNWoyU2ZTeCtIOFFCQnZYa0oKQlBLckVOQWxuZHh4UE9aWDFFaWVaUDQ9Ci0tLS0tRU5EIFBSSVZBVEUgS0VZLS0tLS0K",
    "fingerprint": "fe6b59c0c94996316fa57216932f59f6cc4c6c1c66bee06676c9d4a32b6a0002",
}

domain = "kostuauserflow.s-k-test.ru"
mirror = "kostuauserflowmirror.s-k-test.ru"

# current_environment = os.getenv('envy', 'preprod')
# load_dotenv(f'.env.{current_environment}')
# if current_environment == 'prod':
#    load_dotenv('api_tests\.env.preprod')
# else:
#    load_dotenv('api_tests\.env.preprod')


load_dotenv("api_tests\.env.preprod")


@pytest.fixture(scope="session")
def iam_url():
    return os.getenv("iam_url")


@pytest.fixture(scope="session")
def host():
    return os.getenv("base_url")


@pytest.fixture(scope="session")
def login():
    return {"login": os.getenv("user_login"), "password": os.getenv("user_password")}


@pytest.fixture(scope="session")
def admin_host():
    return os.getenv("admin_url")


@pytest.fixture(scope="session")
def admin_user():
    return [os.getenv("admin_user_login"), os.getenv("admin_user_password")]


@pytest.fixture(scope="session")
def frontend_host():
    return os.getenv("frontend_url")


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
    return os.getenv("stable_res_id")


@pytest.fixture(scope="session")
def stable_dom_id():
    return os.getenv("stable_dom_id")


@pytest.fixture(scope="session")
def do_not_touch_resource():
    return os.getenv("do_not_touch_resource")


@pytest.fixture(scope="session")
def allowed_subnets():
    return os.getenv("allowed_subnets")


@pytest.fixture(scope="session")
def admin_user_uuid():
    return os.getenv("admin_user_uuid")


@pytest.fixture(scope="session")
def common_user_uuid():
    return os.getenv("admin_user_uuid")


@pytest.fixture()
def side_token(iam=os.getenv("iam_url")):
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": os.getenv("side_user_login"),
            "password": os.getenv("side_user_password"),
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
def common_token(iam=os.getenv("iam_url")):
    response = requests.post(
        iam + "/api/login/oauth/access_token",
        {},
        {
            "grant_type": "password",
            "client_id": "SolarCloud",
            "username": os.getenv("user_login"),
            "password": os.getenv("user_password"),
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
def create_resource(host, common_token,do_not_touch_resource):
    resource = Resource(host, common_token["access_token"])
    response = resource.GetResources()
    resource_id = None
    r = response.json()
    try:
        for i in range((r["total_count"]) - 1):
            if r["items"][i]["domains"][0]["url"] == do_not_touch_resource:
                resource_id = r["items"][i]["id"]
                break
            else:
                continue

    except Exception as e:
        resource_id = None
        print(f"error: {e}")

    if None != resource_id:
        resource = Resource(host, common_token["access_token"], resource_id=resource_id)
        response = resource.DeleteResource()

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
                    "data": "103.12.148.105",
                    "mode": "primary",
                    "weight": 50,
                    "max_fails": 0,
                    "fail_timeout": 10,
                    "target_port": 443,
                }
            ],
        }
    )

    return resource_id


# тут начинается уйхета
# --- Настройки Яндекс.Диска ---
YANDEX_DISK_TOKEN = "y0__xDos77eAxjc0Tsg7pP3mRUw9rjV5AdT84YVCTHpQRVwF9Y_66Jq6LGSUA"  # Замените на ваш токен
REMOTE_REPORT_FOLDER = "/reports/"  # Папка на Яндекс.Диске

# Глобальная переменная для хранения пути к локальному отчету
local_report_path = "C:/Users/redconst/PycharmProjects/AutoTests/reports/report.html"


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
    print("ну  че  народ погнали  нахуй")
    yield
    cmd = [
        "testit", "results", "import",
        "--url", "https://team-42dr.testit.software/",
        "-t", "WmJVYUxpcHR5Z2hqYkdIamVR",
        "-pi", "019b4a67-7f26-7596-ab6c-8ba46e94b2bb",
        "-ci", "019b4a67-7f5f-722d-a4f4-4519cb8cf357",
        "-tn", "Test",
        "-r", "reports/report.xml",
        "-s", ".",
        "-ns", "testit_cli",
    ]

    subprocess.run(cmd, check=False)

    token = YANDEX_DISK_TOKEN
    path = REMOTE_REPORT_FOLDER
    name = f"report{
        datetime.strftime(
            datetime.fromisoformat(str(datetime.now())), '%Y-%m-%d_%H:%M:%S'
        )
    }"

    url = f"https://cloud-api.yandex.net/v1/disk/resources?path={path}"
    headers = {
        "Authorization": f"OAuth {token}",
        "Content-Type": "application/json",
    }
    params = {"name": name}

    # закомментить  чтобы  отрубить создание  папки
    response = requests.put(url, headers=headers, params=params)

    if response.status_code == 201:
        print("Папка успешно создана!")
    else:
        print(f"Ошибка при создании папки: {response.status_code} - {response.text}")
    # закомментить  чтобы  отрубить  отправку отчета
    print("Тестирование завершено! ебанный  рроооооооот")


    if local_report_path and os.path.exists(local_report_path):

        upload_to_yandex_disk(
            local_report_path, REMOTE_REPORT_FOLDER + name, YANDEX_DISK_TOKEN
        )