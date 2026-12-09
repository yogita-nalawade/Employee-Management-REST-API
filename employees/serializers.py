
from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.models import Group

from .models import Employee, Department


# Employee Serializer
class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Employee
        fields = "__all__"

    def validate_salary(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Salary must be greater than zero."
            )
        return value

    def validate_email(self, value):
        employees = Employee.objects.filter(email__iexact=value)

        # Ignore the current employee during update
        if self.instance:
            employees = employees.exclude(
                employee_id=self.instance.employee_id
            )

        if employees.exists():
            raise serializers.ValidationError(
                "An employee with this email already exists."
            )

        return value


# Department Serializer
class DepartmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = "__all__"


# User Registration Serializer
class UserRegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "password"
        ]

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )

        # Assign default User role
        user_group, created = Group.objects.get_or_create(
            name="User"
        )

        user.groups.add(user_group)

        return user
