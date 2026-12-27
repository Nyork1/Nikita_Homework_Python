import os
import requests
from dotenv import load_dotenv


load_dotenv()


BASE_URL = "https://ru.yougile.com" + "/api-v2/projects"
TOKEN = os.getenv("YOUGILE_TOKEN")
HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
}


def create_temp_project(title="Тестовый проект"):
    resp = requests.post(BASE_URL, json={"title": title}, headers=HEADERS)
    return resp.json()["id"]


def delete_temp_project(project_id):
    requests.put(
        f"{BASE_URL}/{project_id}",
        json={"deleted": True},
        headers=HEADERS,
    )


def test_create_project_positive():
    payload = {"title": "Автотест POST позитивный"}
    resp = requests.post(BASE_URL, json=payload, headers=HEADERS)
    assert resp.status_code == 201
    project_id = resp.json().get("id")
    assert project_id is not None
    delete_temp_project(project_id)


def test_create_project_negative_empty_title():
    payload = {"title": ""}
    resp = requests.post(BASE_URL, json=payload, headers=HEADERS)
    assert resp.status_code == 400
    assert "error" in resp.json()


def test_update_project_positive():
    project_id = create_temp_project("Проект до обновления")
    payload = {"title": "Проект после обновления"}
    resp = requests.put(
        f"{BASE_URL}/{project_id}", json=payload, headers=HEADERS
    )
    assert resp.status_code == 200
    assert resp.json().get("id") == project_id
    delete_temp_project(project_id)


def test_update_project_negative_invalid_id():
    payload = {"title": "Новое имя"}
    resp = requests.put(
        f"{BASE_URL}/non-existent-id-12345", json=payload, headers=HEADERS
    )
    assert resp.status_code == 404
    assert "error" in resp.json()


def test_get_project_positive():
    project_id = create_temp_project("Проект для GET")
    resp = requests.get(f"{BASE_URL}/{project_id}", headers=HEADERS)
    assert resp.status_code == 200
    body = resp.json()
    assert body.get("id") == project_id
    assert body.get("title") == "Проект для GET"
    delete_temp_project(project_id)


def test_get_project_negative_invalid_id():
    resp = requests.get(
        f"{BASE_URL}/non-existent-id-12345", headers=HEADERS
    )
    assert resp.status_code == 404
    assert "error" in resp.json()
