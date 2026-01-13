from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Organization(Requests_main):
    url = "/api/organization"

    def __init__(self, admin_host, access_token, *, organization_id=None):
        self.host = admin_host
        self.access_token = access_token
        self.organization_id = organization_id
        print("Создание объекта Resource")

    def GetAllOrganizations(self, *, url=url, params=None):
        return self.Get(self.host, f"{url}", params=params, token=self.access_token)

    def GetOrganization(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}/{self.organization_id}",
            params=params,
            token=self.access_token,
        )

    def GetOrganizationServices(self, *, url=url, params=None):
        return self.Get(
            self.host, f"{url}/service", params=params, token=self.access_token
        )

    def PutUpdateOrganization(self, *, url=url, body=None, params=None):
        return self.Put(
            self.host,
            f"{url}/{self.organization_id}",
            body=body,
            params=params,
            token=self.access_token,
        )

    def PostCreateOrganization(self, *, url=url, body=None, params=None):
        return self.Put(
            self.host, f"{url}", body=body, params=params, token=self.access_token
        )

    def DeleteOrganization(self, *, url=url, params=None):  # Delete a resource.
        return self.Delete(
            self.host,
            f"{url}/{self.organization_id}",
            params=params,
            token=self.access_token,
        )
