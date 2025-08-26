from http import HTTPMethod

from fastapi import APIRouter

from routes import apply_routes

from web.controller.user import User

router: APIRouter = APIRouter(prefix="/user")

routes: tuple[tuple[str]] = (
    # 0 - PATH          # 1 - METHOD        # 2 - DEPRECADED     # 3 - CONTORLLER    # 4 - HANDLER
    ("/login",          HTTPMethod.POST,    False,               User,               "login"      ),
    ("/test",           HTTPMethod.GET,     False,               User,               "test"       ),
    ("/test-mock",      HTTPMethod.GET,     False,               User,               "test_mock"  ),
)

apply_routes(router, routes)