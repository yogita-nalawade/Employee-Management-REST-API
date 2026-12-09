from . import repositories


def get_all_employees_service():
    return repositories.get_all_employees()


def get_employee_by_id_service(employee_id):
    return repositories.get_employee_by_id(employee_id)


def search_employees_by_name_service(name):
    return repositories.search_employees_by_name(name)


def filter_employees_by_department_service(department):
    return repositories.filter_employees_by_department(department)


def create_employee_service(data):
    salary = data.get("salary")

    if salary is None or float(salary) <= 0:
        raise ValueError("Salary must be greater than zero.")

    return repositories.create_employee(data)