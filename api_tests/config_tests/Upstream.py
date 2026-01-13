import pytest
from api_autotest.api_tests.negative_tests.api_requests.origins import Origin
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
from api_tests.config_tests.nginx import Nginx
from api_autotest.api_tests.negative_tests.constants import COMMON_USER as common_user

ver_domain = "site.s-k-test.ru"

ver_resource_id = 1125

ver_domain_id = 1901


@pytest.mark.parametrize("common_token", [common_user], indirect=True)
def test_Upstream(host, common_token):
    nginx = Nginx()
    config = nginx.OpenConfig(ver_domain, ver_domain_id)

    upstream_content = nginx.extract_nginx_tag_content(config, "Upstream")
    print("Upstream content:", upstream_content)

    upstream = str(upstream_content[0]).split(",")

    origin = Origin(host, common_token["access_token"], resource_id=ver_resource_id)
    response = origin.GetOrigins()

    for i in range(len(upstream)):
        print(upstream[i])
        if "server" in upstream[i]:
            print("хуйня с говном:", i)
            ip = upstream[i]
            break

    print("айпишник урановый леденец с говном:", ip)

    r = response.json()[0]
    assert (
        f"server {r['data']}:{r['target_port']} weight={r['weight']} max_conns={r['max_fails']} max_fails={r['max_fails']} fail_timeout={r['fail_timeout']}s;"
        in ip
    )
