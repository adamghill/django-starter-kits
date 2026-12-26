from django.core.exceptions import ValidationError
from ninja import NinjaAPI

from blog.api import router

api = NinjaAPI(title="Blog API", version="1.0.0")
api.add_router("", router)


@api.exception_handler(ValidationError)
def invalid(request, exc):
    return api.create_response(request, {"detail": exc.message_dict}, status=422)
