from .models import Employee


def get_all_employees():
    return Employee.objects.all()


def get_employee_by_id(employee_id):
    return Employee.objects.get(employee_id=employee_id)


def search_employees_by_name(name):
    return Employee.objects.filter(full_name__icontains=name)


def filter_employees_by_department(department):
    return Employee.objects.filter(department__iexact=department)


def create_employee(data):
    return Employee.objects.create(**data)