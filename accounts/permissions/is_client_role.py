from rest_framework.permissions import BasePermission

class IsClientRole(BasePermission):
    message = "Solo los clientes pueden acceder a este recurso."

    def has_permission(self, request, view):
        user = request.user
        return user and user.is_authenticated and user.role == 'client'