from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Resource(Requests_main):
    url = ""

    def __init__(self, host, access_token, *, resource_id=None):
        self.host = host
        self.access_token = access_token
        self.resource_id = resource_id
        print("Создание объекта Resource")

    def GetResource(self, *, url=url, params=None):
        return self.Get(
            self.host,
            url + str(self.resource_id),
            params=params,
            token=self.access_token,
        )

    def GetResources(self, *, url=url, params=None):
        return self.Get(self.host, url, params=params, token=self.access_token)

    def PostCreateResource(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host, url, body=body, params=params, token=self.access_token
        )

    def PostImportDomains(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}cloudflare/import_domains",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PutUpdateResource(self, *, url=url, body=None, params=None):
        return self.Put(
            self.host,
            url + str(self.resource_id),
            body=body,
            params=params,
            token=self.access_token,
        )

    def DeleteResource(self, *, url=url, params=None):
        return self.Delete(
            self.host,
            url + str(self.resource_id),
            params=params,
            token=self.access_token,
        )

    def GetValidateDNSTXT(self, *, url=url, params=None):
        return self.Get(
            self.host,
            url + str(self.resource_id) + "/validate_dns/",
            params=params,
            token=self.access_token,
        )

    def GetUserStatus(self, *, url=url, params=None):
        return self.Get(
            self.host, url + "user_status/", params=params, token=self.access_token
        )
