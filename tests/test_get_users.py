import allure
import pytest

pytestmark = pytest.mark.api
@allure.title("Проверка GET-запроса на получение списка юзеров с avatar")
@allure.parent_suite("Autotests")
@allure.suite("API")
def test_get_users(http):
    first_response = http.get("/users", params={"page": 1})
    with allure.step("Проверяем статус код ответа GET"):
        assert first_response.status_code == 200

    total_pages = first_response.json()["total_pages"]

    for page in range(1, total_pages + 1):
        with allure.step(f"Проверяем страницу {page}"):
            if page == 1:
                response = first_response
            else:
                response = http.get("/users", params={"page": page})
            with allure.step("Проверяем статус код страницы"):
                assert response.status_code == 200

            users = response.json()["data"]
            for user in users:
                avatar = user.get("avatar")
                with allure.step(f"Проверяем что поле user {user['id']} заканчивается на .jpg"):
                    assert avatar.endswith(".jpg")
