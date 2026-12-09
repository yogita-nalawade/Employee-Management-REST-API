
from django.urls import path
from . import views

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)


urlpatterns = [

    # Employee APIs
    path("employees/", views.employee_list, name="employee-list"),
    path("employees/<int:employee_id>/", views.employee_detail, name="employee-detail"),
    path("employees/search/", views.search_employee, name="employee-search"),
    path("employees/filter/", views.filter_employees, name="employee-filter"),
    path("employees/add/", views.employee_create, name="employee-create"),
    path("employees/<int:employee_id>/update/", views.employee_update, name="employee-update"),
    path("employees/<int:employee_id>/delete/", views.employee_delete, name="employee-delete"),

    # Department APIs
    path("departments/add/", views.department_create, name="department-create"),
    path("departments/", views.department_list, name="department-list"),
    path("departments/<int:department_id>/", views.department_detail, name="department-detail"),
    path("departments/<int:department_id>/update/", views.department_update, name="department-update"),
    path("departments/<int:department_id>/delete/", views.department_delete, name="department-delete"),
    path("departments/<int:department_id>/employees/", views.department_employees, name="department-employees"),

    # Authentication APIs
    path("auth/register/", views.user_register, name="user-register"),
    path("auth/login/", TokenObtainPairView.as_view(), name="token-obtain-pair"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),

    # Protected APIs
    path("auth/protected/", views.protected_api, name="protected-api"),
    path("auth/admin/", views.admin_protected_api, name="admin-protected-api"),
    path("auth/user/", views.user_protected_api, name="user-protected-api"),

]
