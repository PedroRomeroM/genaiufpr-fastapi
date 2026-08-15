from collections import Counter

from fastapi.testclient import TestClient

from app.main import JOKES, app


client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_lists_all_jokes() -> None:
    response = client.get("/jokes")

    assert response.status_code == 200
    assert len(response.json()) == len(JOKES)


def test_has_ten_jokes_per_category() -> None:
    jokes_per_category = Counter(joke.category for joke in JOKES)

    assert jokes_per_category == {
        "programação": 10,
        "animais": 10,
        "escola": 10,
        "comida": 10,
    }


def test_filters_jokes_by_category() -> None:
    response = client.get("/jokes?category=PROGRAMAÇÃO")

    assert response.status_code == 200
    assert all(joke["category"] == "programação" for joke in response.json())


def test_random_joke_returns_a_known_joke() -> None:
    response = client.get("/jokes/random?category=animais")

    assert response.status_code == 200
    assert response.json()["category"] == "animais"


def test_random_joke_with_unknown_category_returns_not_found() -> None:
    response = client.get("/jokes/random?category=inexistente")

    assert response.status_code == 404


def test_unknown_joke_returns_not_found() -> None:
    response = client.get("/jokes/999")

    assert response.status_code == 404
