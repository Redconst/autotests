from negative_tests.api_requests.request_main import (
    Requests_main,
)


class Statistic(Requests_main):
    url = "/api/protection/v1/statistics/"

    def __init__(self, host, access_token):
        self.host = host
        self.access_token = access_token
        print("Создание объекта Resource")

    def PostGetBandwidth(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}bandwidth/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostGetRequestCount(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}request-count/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostGetResponseCodes(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}response-codes/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostGetGeo(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host, f"{url}geo/", body=body, params=params, token=self.access_token
        )

    def PostGetBSRequestCount(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}bot-shield/request-count/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostGetBSThreatScores(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}bot-shield/threat-scores/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostGetBSCaptcha(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}bot-shield/captcha/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostGetWafRequestCount(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}waf/request-count/",
            body=body,
            params=params,
            token=self.access_token,
        )
