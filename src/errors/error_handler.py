from src.views.http_types.http_response import HttpResponse
from .error_types.http_not_found import HttpNotFound
from .error_types.http_bad_request import HttpBadRequest

def error_handler(error: Exception) -> HttpResponse:
    if isinstance(error, (HttpNotFound)) or isinstance(error, (HttpBadRequest)):
        return HttpResponse(
            status_code=error.status_code,
            body={
                "errors": [{
                    "title": error.name,
                    "detail": error.message
                }]
            }
        )

    return HttpResponse(
        status_code=error.status_code,
        body={
            "errors": [{
                "title": "Server Error",
                "detail": str(error)
            }]
        }
    )