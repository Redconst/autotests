from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from api_autotest.api_tests.negative_tests.api_requests.web_protection import (
    WebProtection,
)
from requests_toolbelt.utils import dump
import os


class Usefull_methods(Resource, WebProtection):
    def __init__(self,host,access_token):
        self.host = host
        self.access_token = access_token
        print("Создание объекта Resource")

#создает ресурс, проверяя на наличие, и если ресурс уже имеет протекшон то пересоздает
    def Create_user(self, domain=os.getenv("DO_NOT_TOUCH_RESOURCE")):
        resource = Resource(self.host, self.access_token)
        response = resource.GetResources()
        r = response.json()
        print(response.json())
        resource_id = None

        try:
            for i in range((r["total_count"])):
                if r["items"][i]["domains"][0]["url"] == domain:
                    resource_id = r["items"][i]["id"]
                    break
                else:
                    continue

        except Exception as e:
            resource_id = None
            print(f"error: {e}")

        if resource_id != None:
            protection = WebProtection(
                self.host, self.access_token, resource_id=resource_id
            )
            response = protection.GetProtection()

            if response.status_code == 200:
                resource = Resource(
                    self.host, self.access_token, resource_id=resource_id
                )
                response = resource.DeleteResource()
                assert response.status_code == 204, (
                    "Ошибка в статус коде, пришло - "
                    + str(response.status_code)
                    + str(dump.dump_all(response).decode("utf-8"))
                    + " ожидалось -"
                    + str(204)
            )
                resource_id = None

        if resource_id == None:
            response = resource.PostCreateResource(
                body={"name": domain, "domains": [{"url": domain}]}
            )

            assert response.status_code == 201, (
                    "Ошибка в статус коде, пришло - "
                    + str(response.status_code)
                    + str(dump.dump_all(response).decode("utf-8"))
                    + " ожидалось -"
                    + str(201)
            )
            resource_id = response.json()["id"]
        return resource_id


    def user(self, domain=os.getenv("DO_NOT_TOUCH_RESOURCE")):
        resource = Resource(self.host, self.access_token)
        response = resource.GetResources()
        r = response.json()
        print(response.json())

        try:
            for i in range((r["total_count"]) - 1):
                if r["items"][i]["domains"][0]["url"] == domain:
                    resource_id = r["items"][i]["id"]
                    break
                else:
                    continue

        except Exception as e:
            resource_id = None
            print(f"error: {e}")

        if resource_id == None:
            response = resource.PostCreateResource(
                body={"name": domain, "domains": [{"url": domain}]}
            )
            resource_id = response.json()["id"]

        return resource_id

    def Create_Resource_Protection(self, domain=os.getenv("DO_NOT_TOUCH_RESOURCE")):
        resource = Resource(self.host, self.access_token)
        response = resource.GetResources()
        r = response.json()
        print(response.json())
        resource_id = None

        try:
            for i in range((r["total_count"]) - 1):
                if r["items"][i]["domains"][0]["url"] == domain:
                    resource_id = r["items"][i]["id"]
                    break
                else:
                    continue

        except Exception as e:
            resource_id = None
            print(f"error: {e}")

        if resource_id != None:
            protection = WebProtection(
                self.host, self.access_token, resource_id=resource_id
            )
            response = protection.GetProtection()

            if response.status_code == 200:
                resource = Resource(
                    self.host, self.access_token, resource_id=resource_id
                )
                response = resource.DeleteResource()
                resource_id = None

        if resource_id == None:
            response = resource.PostCreateResource(
                body={"name": domain, "domains": [{"url": domain}]}
            )
            resource_id = response.json()["id"]
            protection = WebProtection(
                self.host, self.access_token, resource_id=resource_id
            )
            response = protection.PostCreateProtection(
                body={
                    "geoip_mode": "allow_except",
                    "redirect_to_https_enabled": True,
                    "redirect_from_www_enabled": True,
                    "iphash_enabled": True,
                    "origins": [
                        {
                            "data": "103.12.148.105",
                            "mode": "primary",
                            "weight": 50,
                            "max_fails": 0,
                            "fail_timeout": 10,
                            "target_port": 443,
                        }
                    ],
                }
            )

        return resource_id
