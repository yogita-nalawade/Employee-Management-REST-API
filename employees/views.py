
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated

from .exceptions import EmployeeNotFoundException
from . import services
from .serializers import (
    EmployeeSerializer,
    DepartmentSerializer,
    UserRegistrationSerializer
)
from .models import Employee, Department
from .permissions import IsAdminRole, IsUserRole


def serialize_employee(employee):
    return {
        "employee_id": employee.employee_id,
        "full_name": employee.full_name,
        "email": employee.email,
        "phone_number": employee.phone_number,
        "department": employee.department.department_name,
        "designation": employee.designation,
        "salary": str(employee.salary),
        "joining_date": employee.joining_date,
        "status": employee.status,
    }


# GET: Get all employees
@api_view(["GET"])
def employee_list(request):
    employees = services.get_all_employees_service()
    employee_data = [
        serialize_employee(employee)
        for employee in employees
    ]
    return Response(employee_data, status=status.HTTP_200_OK)


# GET: Get employee by ID
@api_view(["GET"])
def employee_detail(request, employee_id):
    try:
        employee = services.get_employee_by_id_service(employee_id)
        return Response(
            serialize_employee(employee),
            status=status.HTTP_200_OK
        )
    except Exception:
        return Response(
            {"error": "Employee not found."},
            status=status.HTTP_404_NOT_FOUND
        )


# GET: Search employee by name
@api_view(["GET"])
def search_employee(request):
    name = request.query_params.get("name")

    if not name:
        return Response(
            {"error": "Please provide an employee name."},
            status=status.HTTP_400_BAD_REQUEST
        )

    employees = services.search_employees_by_name_service(name)
    employee_data = [
        serialize_employee(employee)
        for employee in employees
    ]
    return Response(employee_data, status=status.HTTP_200_OK)


# GET: Filter employees by department
@api_view(["GET"])
def filter_employees(request):
    department = request.query_params.get("department")

    if not department:
        return Response(
            {"error": "Please provide a department name."},
            status=status.HTTP_400_BAD_REQUEST
        )

    employees = services.filter_employees_by_department_service(department)
    employee_data = [
        serialize_employee(employee)
        for employee in employees
    ]
    return Response(employee_data, status=status.HTTP_200_OK)


# POST: Create new employee
@api_view(["POST"])
def employee_create(request):
    serializer = EmployeeSerializer(data=request.data)

    if serializer.is_valid():
        employee = serializer.save()
        return Response(
            {
                "message": "Employee created successfully.",
                "employee": EmployeeSerializer(employee).data
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# PUT and PATCH: Update existing employee
@api_view(["PUT", "PATCH"])
def employee_update(request, employee_id):
    try:
        employee = Employee.objects.get(employee_id=employee_id)
    except Employee.DoesNotExist:
        return Response(
            {"error": "Employee not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    partial = request.method == "PATCH"
    serializer = EmployeeSerializer(
        employee,
        data=request.data,
        partial=partial
    )

    if serializer.is_valid():
        updated_employee = serializer.save()
        return Response(
            {
                "message": "Employee updated successfully.",
                "employee": EmployeeSerializer(updated_employee).data
            },
            status=status.HTTP_200_OK
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# DELETE: Delete employee by ID
@api_view(["DELETE"])
def employee_delete(request, employee_id):
    try:
        employee = Employee.objects.get(employee_id=employee_id)
    except Employee.DoesNotExist:
        raise EmployeeNotFoundException()

    employee.delete()

    return Response(
        {
            "success": True,
            "message": "Employee deleted successfully.",
            "status_code": status.HTTP_200_OK
        },
        status=status.HTTP_200_OK
    )


# POST: Create Department
@api_view(["POST"])
def department_create(request):
    serializer = DepartmentSerializer(data=request.data)

    if serializer.is_valid():
        department = serializer.save()
        return Response(
            {
                "message": "Department created successfully.",
                "department": DepartmentSerializer(department).data
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# GET: Get all Departments
@api_view(["GET"])
def department_list(request):
    departments = Department.objects.all()
    serializer = DepartmentSerializer(departments, many=True)

    return Response(serializer.data, status=status.HTTP_200_OK)


# GET: Get Department by ID
@api_view(["GET"])
def department_detail(request, department_id):
    try:
        department = Department.objects.get(
            department_id=department_id
        )
    except Department.DoesNotExist:
        return Response(
            {"error": "Department not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = DepartmentSerializer(department)
    return Response(serializer.data, status=status.HTTP_200_OK)


# PUT and PATCH: Update Department
@api_view(["PUT", "PATCH"])
def department_update(request, department_id):
    try:
        department = Department.objects.get(
            department_id=department_id
        )
    except Department.DoesNotExist:
        return Response(
            {"error": "Department not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    partial = request.method == "PATCH"
    serializer = DepartmentSerializer(
        department,
        data=request.data,
        partial=partial
    )

    if serializer.is_valid():
        updated_department = serializer.save()
        return Response(
            {
                "message": "Department updated successfully.",
                "department": DepartmentSerializer(updated_department).data
            },
            status=status.HTTP_200_OK
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# DELETE: Delete Department
@api_view(["DELETE"])
def department_delete(request, department_id):
    try:
        department = Department.objects.get(
            department_id=department_id
        )
    except Department.DoesNotExist:
        return Response(
            {"error": "Department not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    try:
        department.delete()
    except Exception:
        return Response(
            {
                "error": "Cannot delete department because employees are assigned to it."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    return Response(
        {"message": "Department deleted successfully."},
        status=status.HTTP_200_OK
    )


# GET: Get employees by Department ID
@api_view(["GET"])
def department_employees(request, department_id):
    try:
        department = Department.objects.get(
            department_id=department_id
        )
    except Department.DoesNotExist:
        return Response(
            {"error": "Department not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    employees = Employee.objects.filter(department=department)
    employee_serializer = EmployeeSerializer(
        employees,
        many=True
    )

    return Response(
        {
            "department": DepartmentSerializer(department).data,
            "employees": employee_serializer.data
        },
        status=status.HTTP_200_OK
    )


# POST: User Registration API
@api_view(["POST"])
@permission_classes([AllowAny])
def user_register(request):
    serializer = UserRegistrationSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()
        return Response(
            {
                "message": "User registered successfully.",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "role": "User"
                }
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# GET: Protected API - Any authenticated user
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def protected_api(request):
    return Response(
        {
            "message": "You have successfully accessed the protected API.",
            "username": request.user.username
        },
        status=status.HTTP_200_OK
    )


# GET: Admin-only Protected API
@api_view(["GET"])
@permission_classes([IsAdminRole])
def admin_protected_api(request):
    return Response(
        {
            "message": "Welcome Admin! You have admin access.",
            "username": request.user.username,
            "role": "Admin"
        },
        status=status.HTTP_200_OK
    )


# GET: User-only Protected API
@api_view(["GET"])
@permission_classes([IsUserRole])
def user_protected_api(request):
    return Response(
        {
            "message": "Welcome User! You have user access.",
            "username": request.user.username,
            "role": "User"
        },
        status=status.HTTP_200_OK
    )
