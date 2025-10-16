import requests
from bs4 import BeautifulSoup, UnicodeDammit

BASE_URL = "https://eproc-consulta-publica-1g.tjmg.jus.br/eproc/"

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Content-Type": "application/x-www-form-urlencoded",
})


def parse_html(resp):
    html = UnicodeDammit(resp.content, ["utf-8", "iso-8859-1"]).unicode_markup
    return BeautifulSoup(html, "html.parser")


def get_html_post(url: str, params: dict, data: dict):
    resp = session.post(url, params=params, data=data)
    return parse_html(resp)


def get_html_get(url: str):
    resp = session.get(url)
    return parse_html(resp)
