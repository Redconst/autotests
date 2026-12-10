from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class WebProtection(Requests_main):
    url = "/api/protection/v1"

    def __init__(self, host, access_token, *, resource_id=None):
        self.host = host
        self.access_token = access_token
        self.resource_id = resource_id
        print("Создание объекта WebProtection")

    def GetAllProtection(self, *, url=url, params=None):
        return self.Get(self.host, f"{url}/", params=params, token=self.access_token)

    def PostCreateProtection(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}/{str(self.resource_id)}",
            body=body,
            params=params,
            token=self.access_token,
        )

    def GetProtection(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}/{str(self.resource_id)}",
            params=params,
            token=self.access_token,
        )

    def PutUpdateProtection(self, *, url=url, body=None, params=None):
        return self.Put(
            self.host,
            f"{url}/{str(self.resource_id)}",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostAddGeoip(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}/{str(self.resource_id)}/geoip/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def GetValidateDNSA(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}/{str(self.resource_id)}/validate_dns/",
            params=params,
            token=self.access_token,
        )

    def PostCreateProtectionQuery(self, *, url=url, body=None):
        return self.Post(
            self.host,
            f"{url}",
            params={"resource_id": self.resource_id},
            body=body,
            token=self.access_token,
        )

    def PostCreateProtectionQueryLots(self, *, url=url, params=None, body=None):
        return self.Post(
            self.host, f"{url}", params=params, body=body, token=self.access_token
        )

    def PutUpdateProtectionQuery(self, *, url=url, body=None):
        return self.Put(
            self.host,
            f"{url}",
            params={"resource_id": self.resource_id},
            body=body,
            token=self.access_token,
        )
