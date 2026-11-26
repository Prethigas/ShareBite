from rest_framework.permissions import BasePermission

from .models import Role


class IsRole(BasePermission):
    """Subclass and set `roles` to restrict an endpoint by user role."""

    roles: tuple = ()

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role in self.roles)


class IsAdminRole(IsRole):
    roles = (Role.ADMIN,)
