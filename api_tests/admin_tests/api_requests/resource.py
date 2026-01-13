from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Resource(Requests_main):
    url = "/api/resource/v1/admin/"

    def __init__(self, admin_host, access_token, *, resource_id=None):
        self.host = admin_host
        self.access_token = access_token
        self.resource_id = resource_id
        print("Создание объекта Resource")

    def GetResources(
        self, *, url=url, params=None
    ):  # Get resources for multiple users.
        return self.Get(
            self.host, f"{url}user/resource/", params=params, token=self.access_token
        )

    def DeleteResource(self, *, url=url, params=None):  # Delete a resource.
        return self.Delete(
            self.host,
            f"{url}user/resource/{self.resource_id}",
            params=params,
            token=self.access_token,
        )

    def PostAddFileRestrictedDomain(
        self, *, url=url, body=None, params=None
    ):  # Add File Restricted Domain
        return self.Post(
            self.host,
            f"{url}restricted_domain_names/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def GetRestrictedDomain(self, *, url=url, params=None):  # Get domains
        return self.Get(
            self.host,
            f"{url}restricted_domain/",
            params=params,
            token=self.access_token,
        )

    def PostAddRestrictedDomain(
        self, *, url=url, body=None, params=None
    ):  # Add Restricted Domain
        return self.Post(
            self.host,
            f"{url}restricted_domain/",
            body=body,
            params=params,
            token=self.access_token,
        )

    def GetIsAvailable(self, *, url=url, params=None):  # is available
        return self.Get(
            self.host,
            f"{url}restricted_domain/available/",
            params=params,
            token=self.access_token,
        )

    def PostDeleteRestrictedDomains(
        self, *, url=url, body=None, params=None
    ):  # Delete Restricted Domains
        return self.Post(
            self.host,
            f"{url}restricted_domain/delete/",
            body=body,
            params=params,
            token=self.access_token,
        )
