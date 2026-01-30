import requests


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
