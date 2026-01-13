from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Protection(Requests_main):
    url = "/api/protection/v1/admin/"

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
        self.protection_id = protection_id
        self.user_uuid = user_uuid
        self.vhost_id = vhost_id
        print("Создание объекта Resource")

    def GetProtections(
        self, *, url=url, params=None
    ):  # Get protections for multiple users.
        return self.Get(
            self.host, f"{url}user/protection/", params=params, token=self.access_token
        )

    def PostUpdateProtectionThreshold(
        self, *, url=url, body=None, params=None
    ):  # Update threshold protection params.
        return self.Post(
            self.host,
            f"{url}user/protection/{self.protection_id}/threshold/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def GetBilling(self, *, url=url, params=None):  # Get billing
        return self.Get(
            self.host,
            f"{url}user/{self.user_uuid}/billing/",
            params=params,
            token=self.access_token,
        )

    def PostUploadVhostCustom(
        self, *, url=url, body=None, params=None
    ):  # Upload custom config.
        return self.Post(
            self.host,
            f"{url}configuration/vhost/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def GetVhostCustom(self, *, url=url, params=None):  # Get custom config.
        return self.Get(
            self.host,
            f"{url}configuration/vhost/{self.vhost_id}",
            params=params,
            token=self.access_token,
        )
