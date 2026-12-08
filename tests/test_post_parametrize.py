import pytest
import allure

pytestmark = pytest.mark.api

@allure.title("Параметризированный тест на создание пользователя {name}, {job}")
@allure.parent_suite("Autotests")
@allure.suite("API")
@pytest.mark.parametrize(
    "name, job",
    [
    ("Bob", "QA"),
    ("Alex", "Frontend-developer"),
    ("Maria", "DevOps"),
    ],
    ids=["bob-qa", "alex-front", "maria-devops"],
)
def test_post_parametrize(http, name, job):
    response = http.post("/users", json={"name": name, "job": job})
    with allure.step("Проверяем статус код на создание сущности"):
        assert response.status_code == 201
        allure.attach(
            f"Статус код: {response.status_code}\n",
            name="Статус код",
            attachment_type=allure.attachment_type.TEXT,
        )

    response_json = response.json()
    with allure.step("Проверяем что значение name в response равно значению name из request"):
        assert response_json["name"] == name
        allure.attach(
            f"В запросе: {name}\n"
            f"В ответе:  {response_json['name']}\n",
            name="Сравнение name",
            attachment_type=allure.attachment_type.TEXT,
        )
    with allure.step("Проверяем что значение job в response равно значению job из request"):
        assert response_json["job"] == job
        allure.attach(
            f"В запросе: {job}\n"
            f"В ответе:  {response_json['job']}\n",
            name="Сравнение job",
            attachment_type=allure.attachment_type.TEXT,
        )
    with allure.step("Проверяем что значение id находится в диапазоне от 1 до 1000"):
        assert 1 <= int(response_json["id"]) <= 1000
        allure.attach(
            f"id: {response_json['id']}\n",
            name="id пользователя",
            attachment_type=allure.attachment_type.TEXT,
        )