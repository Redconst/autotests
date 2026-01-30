from negative_tests.api_requests.request_main import (
    Requests_main,
)


class Aura(Requests_main):
    SC_url = "/api/scanguard/v1/audit/"
    RS_url = "/api/resource/v1/audit/"

    def __init__(self, host, access_token, *, resource_id=None):
        self.host = host
        self.access_token = access_token
        self.resource_id = resource_id
        print("Создание объекта Resource")

    def PostCreateAuditViewSC(self, *, url=SC_url, body=None, params=None):
        return self.Post(
            self.host, url, body=body, params=params, token=self.access_token
        )

    def GetAuditViewSC(self, *, url=SC_url, params=None):
        return self.Get(self.host, url, params=params, token=self.access_token)

    def GetAuditsViewSC(self, *, url=SC_url, params=None):
        return self.Get(
            self.host,
            f"{url}{self.resource_id}/audits",
            params=params,
            token=self.access_token,
        )

    def PostCreateAuditViewRS(self, *, url=RS_url, body=None, params=None):
        return self.Post(
            self.host, url, body=body, params=params, token=self.access_token
        )

    def GetAuditViewRS(self, *, url=RS_url, params=None):
        return self.Get(self.host, url, params=params, token=self.access_token)

    def GetAuditsViewRS(self, *, url=RS_url, params=None):
        return self.Get(
            self.host,
            f"{url}{self.resource_id}/audits",
            params=params,
            token=self.access_token,
        )
