
from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):

    print("ORIGINAL API ERROR:", repr(exc))

    response = exception_handler(exc, context)

    if response is not None:

        if isinstance(response.data, dict) and "detail" in response.data:
            message = str(response.data["detail"])
        else:
            message = response.data

        response.data = {
            "success": False,
            "message": message,
            "status_code": response.status_code
        }

    return response
