from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Payment(Requests_main):
    url = "/api/payment/v1/admin/tariff/"
    url_a = "/api/payment/v1/admin/"

    def __init__(
        self, admin_host, access_token, *, user_uuid=None, tariff_id=None, task_id=None
    ):
        self.host = admin_host
        self.access_token = access_token
        self.user_uuid = user_uuid
        self.tariff_id = tariff_id
        self.task_id = task_id

    def PostCreateTariff(
        self, *, url=url, body=None, params=None
    ):  # Create a new tariff.
        return self.Post(
            self.host, url, body=body, params=params, token=self.access_token
        )

    def GetAllTariffs(self, *, url=url, params=None):  # Get all tariffs.
        return self.Get(self.host, url, params=params, token=self.access_token)

    def GetTariff(self, *, url=url, params=None):  # Get a tariff.
        return self.Get(
            self.host, f"{url}{self.tariff_id}/", params=params, token=self.access_token
        )

    def PutUpdateTariff(
        self, *, url=url, body=None, params=None
    ):  # Update a tariff by payload.
        return self.Put(
            self.host,
            f"{url}{self.tariff_id}/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def DeleteTariff(self, *, url=url, params=None):  # Delete Tariff
        return self.Delete(
            self.host, f"{url}{self.tariff_id}/", params=params, token=self.access_token
        )

    def PostAddWallet(
        self, *, url=url, body=None, params=None
    ):  # Add money to user wallet by admin.
        return self.Post(
            self.host,
            f"{url}user/wallet/",
            body=body,
            params=params,
            token=self.access_token,
        )

    # Update user tariff.end_date for a standard tariff indicates the end of the first billing period,
    # while for a demo tariff it defines the end date of the demo period.
    def PutUpdateUserTariff(self, *, url=url, body=None, params=None):
        return self.Put(
            self.host, f"{url}user/", body=body, params=params, token=self.access_token
        )

    # The user can unsubscribe from the tariff only after the current billing period ends.
    # The usertariff has been set to last_period=True and will be removed at the end of the current billing period.
    def DeleteUserTariff(self, *, url=url, params=None):  # Schedule Delete Usertariff
        return self.Delete(
            self.host, f"{url}user/", params=params, token=self.access_token
        )

    def GetBalance(self, *, url=url, params=None):  # Get usertariff balance
        return self.Get(
            self.host, f"{url}user/tariff/", params=params, token=self.access_token
        )

    def PostSubscribeToTariff(
        self, *, url=url, body=None, params=None
    ):  # Subscribe user to tariff by admin.
        return self.Post(
            self.host,
            f"{url}user/{self.tariff_id}",
            body=body,
            params=params,
            token=self.access_token,
        )

    def GetBillingInfo(self, *, url=url_a, params=None):  # Get usertariff balance
        return self.Get(
            self.host,
            f"{url}user/{self.user_uuid}/billing-info/",
            params=params,
            token=self.access_token,
        )

    def GetBillingTask(self, *, url=url_a, params=None):  # Get billing task by id.
        return self.Get(
            self.host,
            f"{url}task/{self.task_id}",
            params=params,
            token=self.access_token,
        )
