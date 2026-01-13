from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Statistic(Requests_main):
    url = "/api/protection/v1/admin/user/"

    def __init__(
        self,
        admin_host,
        access_token,
        *,
        protection_id=None,
        user_uuid=None,
        vhost_id=None,
    ):
        self.host = admin_host
        self.access_token = access_token
        self.user_uuid = user_uuid
        print("Создание объекта Resource")

    def PostGetBandwidth(self, *, url=url, body=None, params=None):  # Get bandwidth
        return self.Post(
            self.host,
            f"{url}{self.user_uuid}/statistic/bandwidth/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostGetRequestCount(
        self, *, url=url, body=None, params=None
    ):  # Get request count
        return self.Post(
            self.host,
            f"{url}{self.user_uuid}/statistic/request-count/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostGetResponseCodes(
        self, *, url=url, body=None, params=None
    ):  # Get response codes
        return self.Post(
            self.host,
            f"{url}{self.user_uuid}/statistic/response-codes/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostGetGeo(self, *, url=url, body=None, params=None):  # Get geo
        return self.Post(
            self.host,
            f"{url}{self.user_uuid}/statistic/geo/",
            body=body,
            params=params,
            token=self.access_token,
        )
