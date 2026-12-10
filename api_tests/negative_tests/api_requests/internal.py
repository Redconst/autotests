from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)
from requests.auth import HTTPBasicAuth


class Internal(Requests_main):
    url = ""
    url_res = ""

    def __init__(self, host, *, user_uuid=None):
        self.host = host  # asdCJA2ja
        # dev ("payment", "konruq-kyzdib-reMda3")
        #prod ("apiddos", "zEXX\"Gq~PQ'k75g")
        self.auth = HTTPBasicAuth("payment", "konruq-kyzdib-reMda3")
        self.user_uuid = user_uuid
        print("Создание объекта Resource")

    def PostGetBilling(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host, f"{url}billing/", body=body, params=params, auth=self.auth
        )

    def PostGetProtections(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host, f"{url}protection/", body=body, params=params, auth=self.auth
        )

    def PostGetBandwidth(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}bandwidth/{self.user_uuid}",
            body=body,
            params=params,
            auth=self.auth,
        )

    def PostGetRequestCount(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}request-count/{self.user_uuid}",
            body=body,
            params=params,
            auth=self.auth,
        )

    def PostGetResponseCodes(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}response-codes/{self.user_uuid}",
            body=body,
            params=params,
            auth=self.auth,
        )

    def PostGetGeo(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}geo/{self.user_uuid}",
            body=body,
            params=params,
            auth=self.auth,
        )

    def PostForceRevalidate(self, *, url=url, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}force-revalidate/",
            body=body,
            params=params,
            auth=self.auth,
        )

    def GetUserTariff(self, *, params=None):
        return self.Get(
            self.host,
            f"/api/payment/v1/internal/user-tariff/{self.user_uuid}",
            params=params,
            auth=self.auth,
        )

    def PostGetResourcesRes(self, *, url=url_res, body=None, params=None):
        return self.Post(
            self.host, f"{url}resource/", body=body, params=params, auth=self.auth
        )

    def PostForceRevalidateRes(self, *, url=url_res, body=None, params=None):
        return self.Post(
            self.host,
            f"{url}force-revalidate/",
            body=body,
            params=params,
            auth=self.auth,
        )

    def PostGetVhostCustom(self, *, url=url_res, body=None, params=None):
        return self.Post(
            self.host, f"{url}vhost-custom/", body=body, params=params, auth=self.auth
        )

    def GetVhostCustom(self, *, url=url, vhost_id, params=None):
        return self.Get(
            self.host, f"{url}vhost-custom/{vhost_id}", params=params, auth=self.auth
        )

    def GetVhostMap(self, *, url=url, params=None):
        return self.Get(self.host, f"{url}vhost-map/", params=params, auth=self.auth)
