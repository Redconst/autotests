from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Healthcheck(Requests_main):
    url = ""

    def __init__(self, host, access_token):
        self.host = host
        self.access_token = access_token
        print("Создание объекта WebProtection")

    def GetHealthcheckProtection(self, *, url=url, params=None):
        return self.Get(
            self.host, f"/api/protection{url}", params=params, token=self.access_token
        )

    def GetHealthcheckResource(self, *, url=url, params=None):
        return self.Get(
            self.host, f"/api/resource{url}", params=params, token=self.access_token
        )

    def GetHealthcheck(self, *, url=url, params=None):
        return self.Get(
            self.host, f"/api/healthcheck/", params=params, token=self.access_token
        )

    def GetHealthcheckPayment(self, *, url=url, params=None):
        return self.Get(
            self.host, f"/api/payment{url}", params=params, token=self.access_token
        )
