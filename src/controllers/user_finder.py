from src.models.repositories.interfaces.users_repository import UsersRepositoryInterface
from src.errors.error_types.http_not_found import HttpNotFound
from .interfaces.user_finder import UserFinderInterface

class UserFinder(UserFinderInterface):
    def __init__(self, users_repository: UsersRepositoryInterface):
        self.__users_repository = users_repository

    def find_by_person_name(self, person_name: str) -> dict:
        selected_users = self.__select_and_validate_user(person_name)
        return self.__format_response(selected_users)

    def __select_and_validate_user(self, person_name: str) -> list:
        selected_users = self.__users_repository.select_user(person_name)
        if (not selected_users or len(selected_users) == 0):
            raise HttpNotFound("Usuario não encontrado!")

        return selected_users

    def __format_response(self, selected_user: list) -> dict:
        formmatted_user = []
        for users in selected_user:
            formmatted_user.append({
                "id": users.id,
                "person_name": users.person_name,
                "age": users.age
            })

        return {
            "Type": "Users",
            "Count": len(formmatted_user),
            "attributes": formmatted_user
        }
