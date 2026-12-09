
from rest_framework.permissions import BasePermission


class IsAdminRole(BasePermission):
    """
    Allow access only to users who belong to the Admin group.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name="Admin").exists()
        )


class IsUserRole(BasePermission):
    """
    Allow access only to users who belong to the User group.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name="User").exists()
        )
