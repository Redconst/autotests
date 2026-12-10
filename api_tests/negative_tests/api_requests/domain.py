from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Domain(Requests_main):
    url = ""

    def __init__(self, host, access_token, *, resource_id=None, domain_id=None):
        self.host = host
        self.access_token = access_token
        self.resource_id = resource_id
        self.domain_id = domain_id
        print("Создание объекта Domain")

    def GetDomains(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}{str(self.resource_id)}/domains/",
            params=params,
            token=self.access_token,
        )

    def PostCreateDomains(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}{str(self.resource_id)}/domains/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def DeleteDomains(self, *, url=url, params=None):
        return self.Delete(
            self.host,
            f"{url}{str(self.resource_id)}/domains/",
            params=params,
            token=self.access_token,
        )

    def GetDomain(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}{str(self.resource_id)}/domains/{self.domain_id}",
            params=params,
            token=self.access_token,
        )
