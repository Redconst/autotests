from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Waf(Requests_main):
    url = "/api/protection/v1/"

    def __init__(self, host, access_token, *, resource_id=None, exceptions_id=None):
        self.host = host
        self.access_token = access_token
        self.resource_id = resource_id
        self.exceptions_id = exceptions_id
        print("Создание объекта Resource")

    def GetWAFControllerInfo(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}{str(self.resource_id)}/waf/",
            params=params,
            token=self.access_token,
        )

    def PutUpdateWafControllerInfo(self, *, url=url, body=None, params=None):
        return self.Put(
            self.host,
            f"{url}{str(self.resource_id)}/waf/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostCreateWafException(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}waf/exceptions/save/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def DeleteException(self, *, url=url, params=None):
        return self.Delete(
            self.host,
            f"{url}waf/exceptions/{self.exceptions_id}",
            params=params,
            token=self.access_token,
        )

    def PostGetExceptions(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}waf/exceptions/get/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def GetExceptions(self, *, url=url, params=None):
        return self.Get(
            self.host, f"{url}waf/exceptions/", params=params, token=self.access_token
        )

    def PostGetFails(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}waf/fails/",
            body=body,
            params=params,
            token=self.access_token,
        )
