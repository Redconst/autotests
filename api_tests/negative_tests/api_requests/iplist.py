from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class IpList(Requests_main):
    url = ""

    def __init__(self, host, access_token, *, resource_id=None):
        self.host = host
        self.access_token = access_token
        self.resource_id = resource_id
        print("Создание объекта origins")

    def GetBlackList(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}{str(self.resource_id)}/list/black/",
            params=params,
            token=self.access_token,
        )

    def GetWhiteList(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}{str(self.resource_id)}/list/white/",
            params=params,
            token=self.access_token,
        )

    def PostCreateBlackList(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}{str(self.resource_id)}/list/black/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostCreateWhiteList(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}{str(self.resource_id)}/list/white/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def DeleteBlackList(self, *, url=url, params=None):
        return self.Delete(
            self.host,
            f"{url}{str(self.resource_id)}/list/black/",
            params=params,
            token=self.access_token,
        )

    def DeleteWhiteList(self, *, url=url, params=None):
        return self.Delete(
            self.host,
            f"{url}{str(self.resource_id)}/list/white/",
            params=params,
            token=self.access_token,
        )
