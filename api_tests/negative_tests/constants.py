import os


def env_value(*names, default=None):
    for name in names:
        value = os.getenv(name)
        if value not in (None, ""):
            return value
    return default


USER = {
    "login": env_value("side_user_login", "SIDE_USER_LOGIN"),
    "password": env_value("side_user_password", "SIDE_USER_PASSWORD"),
}
COMMON_USER = {
    "login": env_value("user_login", "USER_LOGIN"),
    "password": env_value("user_password", "USER_PASSWORD"),
}

CERT = env_value("CUSTOM_CERTIFICATE")
PRIVATE = env_value("CUSTOM_PRIVATE_KEY")

OLD_CERT = env_value("OLD_CERT")
OLD_PRIVATE = env_value("OLD_PRIVATE")
STABLE_RES_ID = env_value("stable_res_id", "STABLE_RES_ID")
STABLE_DOM_ID = env_value("stable_dom_id", "STABLE_DOM_ID")
