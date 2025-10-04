import pytest
from .user_creator import UserCreator

class UserRepositoryMock:

    def __init__(self):
        self.select_user_att = {}
        self.insert_user_att = {}

    def select_user(self, person_name: str) -> list:
        self.select_user_att["person_name"] = person_name
        return []

    def insert_user(self, person_name: str, age: int, height: float) -> None:
        self.insert_user_att["person_name"] = person_name
        self.insert_user_att["age"] = age
        self.insert_user_att["height"] = height

class UserRepositoryMockWithError:
    def __init__(self):
        self.select_user_att = {}
        self.insert_user_att = {}

    def select_user(self, person_name: str) -> list:
        return [1, 2, 3]



def test_insert_new_user():
    mock_repository = UserRepositoryMock()
    user_creator = UserCreator(mock_repository)

    person_name = "my_person_name"
    age = 33
    height = 1.75

    response = user_creator.insert_new_user(person_name, age, height)

    assert mock_repository.select_user_att["person_name"] == person_name

    assert mock_repository.insert_user_att["person_name"] == person_name
    assert mock_repository.insert_user_att["age"] == age
    assert mock_repository.insert_user_att["height"] == height

    assert isinstance(response, dict)
    assert "Type" in response
    assert response["count"] == 1
    assert response["message"] == 'Usuário Cadastrado com sucesso'

def test_insert_new_user_with_error():
    mock_repository = UserRepositoryMockWithError()
    user_creator = UserCreator(mock_repository)

    with pytest.raises(Exception) as ex_info:
        user_creator.insert_new_user("something", 33, 1.11)

    assert str(ex_info.value) == "Usuário Ja cadastrado!"

