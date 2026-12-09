
from rest_framework.exceptions import APIException
from rest_framework import status


class EmployeeNotFoundException(APIException):
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = "Employee not found."
    default_code = "employee_not_found"
