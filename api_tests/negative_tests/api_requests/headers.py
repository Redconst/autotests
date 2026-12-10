from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Header(Requests_main):
    url = ""

    def __init__(self, host, access_token, *, resource_id=None, header_id=None):
        self.host = host
        self.access_token = access_token
        self.resource_id = resource_id
        self.header_id = header_id
        print("Создание объекта Domain")

    def GetHeaders(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}{str(self.resource_id)}/headers/",
            params=params,
            token=self.access_token,
        )

    def PostCreateHeader(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}{str(self.resource_id)}/headers/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def DeleteHeaders(self, *, url=url, params=None):
        return self.Delete(
            self.host,
            f"{url}{str(self.resource_id)}/headers/",
            params=params,
            token=self.access_token,
        )

    def GetHeader(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}{str(self.resource_id)}/headers/{self.header_id}",
            params=params,
            token=self.access_token,
        )
