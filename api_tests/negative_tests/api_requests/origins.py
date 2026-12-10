from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Origin(Requests_main):
    url = ""

    def __init__(self, host, access_token, *, resource_id=None):
        self.host = host
        self.access_token = access_token
        self.resource_id = resource_id
        print("Создание объекта origins")

    def GetOrigins(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}{str(self.resource_id)}/origins/",
            params=params,
            token=self.access_token,
        )

    def PostCreateOrigins(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}{str(self.resource_id)}/origins/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def DeleteOrigins(self, *, url=url, params=None):
        return self.Delete(
            self.host,
            f"{url}{str(self.resource_id)}/origins/",
            params=params,
            token=self.access_token,
        )
