import json
from urllib import request


def fetch_json(url):
    with request.urlopen(url) as resp:
        data = resp.read().decode("utf-8")
    return json.loads(data)


