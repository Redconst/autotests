import requests


def formatheaders(bearer_token):
    return {"Authorization": f"Bearer {bearer_token}", "Cache-Control": "no-store"}


class Requests_main:
    def __init__(self):
        print("Создание объекта Requests")

    def Get(self, admin_host, url, *, params=None, token=None, auth=None):
        response = requests.get(
            admin_host + url, params=params, headers=formatheaders(token), auth=auth
        )
        return response

    def Post(self, admin_host, url, *, params=None, body=None, token=None, auth=None):
        response = requests.post(
            admin_host + url,
            params=params,
            json=body,
            headers=formatheaders(token),
            auth=auth,
        )
        return response

    def Put(self, admin_host, url, *, params=None, body=None, token=None, auth=None):
        response = requests.put(
            admin_host + url,
            params=params,
            json=body,
            headers=formatheaders(token),
            auth=auth,
        )
        return response

    def Delete(self, admin_host, url, *, params=None, token=None, auth=None):
        response = requests.delete(
            admin_host + url, params=params, headers=formatheaders(token), auth=auth
        )
        return response
