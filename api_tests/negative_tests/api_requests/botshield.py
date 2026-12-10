from api_autotest.api_tests.negative_tests.api_requests.request_main import (
    Requests_main,
)


class Botshield(Requests_main):
    url = ""

    def __init__(self, host, access_token, *, resource_id):
        self.host = host
        self.access_token = access_token
        self.resource_id = resource_id
        print("Создание объекта Resource")

    def GetResourceBotshield(self, *, url=url, params=None):
        return self.Get(
            self.host,
            f"{url}{str(self.resource_id)}/bot-shield/",
            params=params,
            token=self.access_token,
        )

    def PutUpdateResourceBotshield(self, *, url=url, body=None, params=None):
        return self.Put(
            self.host,
            f"{url}{str(self.resource_id)}/bot-shield/",
            body=body,
            params=params,
            token=self.access_token,
        )
