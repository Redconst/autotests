from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Meta(Requests_main):
    url = "/api/protection/v1/meta/"
    url_res = "/api/resource/v1/meta/"

    def __init__(self, host, access_token):
        self.host = host
        self.access_token = access_token
        print("Создание объекта Resource")

    def GetCountryCode(self, *, url=url, params=None):
        return self.Get(
            self.host, f"{url}country_code/", params=params, token=self.access_token
        )

    def GetVars(self, *, url=url, params=None):
        return self.Get(
            self.host, f"{url}vars/", params=params, token=self.access_token
        )

    def GetOrigins(self, *, url=url, params=None):
        return self.Get(
            self.host, f"{url}origins/", params=params, token=self.access_token
        )

    def GetDomainAvailable(self, *, url=url_res, params=None):
        return self.Get(
            self.host, f"{url}domain_available/", params=params, token=self.access_token
        )

    def GetWafRule(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}waf_rule_metadata/",
            params=params,
            token=self.access_token,
        )
