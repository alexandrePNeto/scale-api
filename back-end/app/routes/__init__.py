from fastapi import APIRouter

PATH: int = 0
HTTP_METHOD: int = 1
DEPRECADED: int = 2

CONTROLLER: int = 3
HANDLER: int = 4

def apply_routes(router: APIRouter, routes: tuple[tuple[str]]) -> None:
    for route in routes:
        router.add_api_route(
           path=route[PATH],
           methods=[route[HTTP_METHOD]],
           deprecated=route[DEPRECADED],

           endpoint=eval("__import__('%s', None, locals(), ['%s']).%s.%s"
            % (route[CONTROLLER].__module__, route[CONTROLLER].__name__, route[CONTROLLER].__name__, route[HANDLER]))
        )