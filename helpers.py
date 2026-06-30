import random
import string

import requests

import urls
from data import TestData


def generate_random_email():
    random_part = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"maksat_{random_part}@yandex.ru"


def generate_user_data():
    return {
        "email": generate_random_email(),
        "password": TestData.PASSWORD,
        "name": TestData.NAME
    }


def create_user():
    user = generate_user_data()
    response = requests.post(urls.CREATE_USER, json=user)
    response_body = response.json()

    return user, response_body["accessToken"], response_body["refreshToken"]


def delete_user(access_token):
    requests.delete(
        urls.DELETE_USER,
        headers={"Authorization": access_token}
    )