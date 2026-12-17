import os
import requests

TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"
def get_profile(username):
    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url, timeout=5, headers=HEADERS)
        if response.status_code == 404:
            return "User not found"
        elif response.status_code == 403:
            return "API rate limit exceeded. Please try again later."
        else:
            return response.json()
    except requests.exceptions.Timeout:
        return "Request timed out"

    except requests.exceptions.ConnectionError:
        return "Connection failed"


def get_repositories(username):
    url=f"https://api.github.com/users/{username}/repos"
    try:
        response=requests.get(url, timeout=5, headers=HEADERS)
        if response.status_code == 404:
            return "User not found"
        elif response.status_code == 403:
            return "API rate limit exceeded. Please try again later."
        else:
            return response.json()
    except requests.exceptions.Timeout:
        return "Request timed out"
    except requests.exceptions.ConnectionError:
        return "Connection failed"