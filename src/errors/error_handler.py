from src.views.http_types.http_response import HttpResponse
from .error_types.http_not_found import HttpNotFound
from .error_types.http_bad_request import HttpBadRequest
from .error_types.http_unprocessable_entity import HttpUnprocessableEntity

def error_handler(error: Exception) -> HttpResponse:
    if isinstance(error, (HttpNotFound, HttpBadRequest, HttpUnprocessableEntity)):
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
        status_code=500,
        body={
            "errors": [{
                "title": "Server Error",
                "detail": str(error)
            }]
        }
    )