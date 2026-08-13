from rest_framework import status
from rest_framework.response import Response


class ResponseMessageEnum:
    SUCCESS = str("Success")
    FAILED = str("Failed")


def custom_error_response(_message=ResponseMessageEnum.FAILED,
                          _description="",
                          _data=None,
                          _status=status.HTTP_400_BAD_REQUEST):
    return Response(
        {"message": _message,
         "description": _description,
         "data": _data
         },
        status=_status,
    )
