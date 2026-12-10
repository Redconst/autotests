import pytest
import requests
import jwt
from requests_toolbelt.utils import dump
import requests
from dotenv import load_dotenv
import os
from api_autotest.api_tests.negative_tests.api_requests.web_protection import (
    WebProtection,
)
from api_autotest.api_tests.negative_tests.api_requests.resource import Resource
