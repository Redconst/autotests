import requests
from requests_toolbelt.utils import dump

def formatheaders(bearer_token):
    return {"Authorization": f"Bearer {bearer_token}", "Cache-Control": "no-store"}


class Requests_main:
    def __init__(self):
        print("Создание объекта Requests")

    def Get(self, host, url, *, params=None, token=None, auth=None):
        response = requests.get(
            host + url, params=params, headers=formatheaders(token), auth=auth
        )
        return response

    def Post(self, host, url, *, params=None, body=None, token=None, auth=None):
        response = requests.post(
            host + url,
            params=params,
            json=body,
            headers=formatheaders(token),
            auth=auth,
        )
        return response

    def Put(self, host, url, *, params=None, body=None, token=None, auth=None):
        response = requests.put(
            host + url,
            params=params,
            json=body,
            headers=formatheaders(token),
            auth=auth,
        )
        return response

    def Delete(self, host, url, *, params=None, token=None, auth=None):
        response = requests.delete(
            host + url, params=params, headers=formatheaders(token), auth=auth
        )
        return response

    #метод для проверки полученного ответа. принимает на вход тело ответа, ожидаемые результат и статус код
    #НЕ возвращает результат, дергает assert внутри себя. Текст ошибки ищется во всем теле ответа (и msg и details)
    def Check(self, response, expected_code, expected_response, logs_on  = True ):
        logs=("Ошибка в статус коде, пришло - "
                + str(response.status_code))

        if logs_on:
            logs = ("Ошибка в статус коде, пришло - "
                + str(response.status_code)
                + str(dump.dump_all(response).decode("utf-8"))
                + " ожидалось -"
                + str(expected_code))

        assert response.status_code == expected_code, logs

        if str(expected_code)[0] == "4" :
            # логика для определения, где искать смысловой ответ (response_place), в случае 400 го кода

            try:
                msg = response.json()["detail"][0]["msg"]
            except Exception as e:
                msg = False
                print(f"error: {e}")

            try:
                detail = response.json()["detail"]
            except Exception as e:
                detail = False
                print(f"error: {e}")

            assert detail == expected_response  or msg == expected_response, logs


