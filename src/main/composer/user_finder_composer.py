from src.models.connection.db_connection_handler import DbConnectionHandler
from src.models.repositories.users_repository import UsersRepository
from src.controllers.user_finder import UserFinder
from src.views.user_finder_view import UserFinderView

def user_finder_composer():
    conn = DbConnectionHandler()
    model = UsersRepository(conn)
    constroller = UserFinder(model)
    view = UserFinderView(constroller)
    return view
