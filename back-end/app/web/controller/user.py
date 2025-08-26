from fastapi import status
from fastapi import Form
from fastapi import Depends
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from fastapi.responses import PlainTextResponse

from controllers.user import UserController

from web.const import HEADER_X_WWW_FORM_URLENCODED

from web.model.user import UserLogin

from repository.database.database import get_db
from repository.database.database import Database

class User:
    @classmethod
    def login(cls, request: Request, form: UserLogin = Form(), db: Database = Depends(get_db)) -> JSONResponse:
        if request.headers.get("content-type", "") != HEADER_X_WWW_FORM_URLENCODED:
            return JSONResponse({ "message": "Invalid request" }, status_code=status.HTTP_400_BAD_REQUEST)

        attempt: dict = UserController(db).do_login(form.login, form.password)

        if not attempt.get("acess_token"):
            return JSONResponse(content=attempt, status_code=status.HTTP_401_UNAUTHORIZED)

        return JSONResponse(content=attempt, status_code=status.HTTP_202_ACCEPTED)

    @classmethod
    def test(cls, request: Request) -> PlainTextResponse:
        return PlainTextResponse("oi", status_code=status.HTTP_200_OK)

    @classmethod
    def test_mock(cls, db: Database = Depends(get_db)) -> PlainTextResponse:
        try:
            db.start_transaction()

            return PlainTextResponse(db.get_user()[1]["name"], status_code=status.HTTP_200_OK)

        except Exception as e:
            return PlainTextResponse(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                content=str(e)
            )

        finally:
            db.stop_transaction()
