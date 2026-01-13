from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Iam(Requests_main):
    url = "/api/organization/"

    def __init__(self, admin_host, access_token, *, user_uuid=None):
        self.host = admin_host
        self.access_token = access_token
        self.user_uuid = user_uuid
        print("Создание объекта Resource")

    def PostCreateUser(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host, f"{url}/user", body=body, params=params, token=self.access_token
        )

    def GetTokens(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}/access_token/{self.user_uuid}",
            params=params,
            token=self.access_token,
        )

    def GetUsers(self, *, url=url, params=None):
        return self.Get(
            self.host, f"{url}/user", params=params, token=self.access_token
        )

    def DeleteUser(self, *, url=url, params=None):
        return self.Delete(
            self.host,
            f"{url}user/{self.user_uuid}",
            params=params,
            token=self.access_token,
        )
