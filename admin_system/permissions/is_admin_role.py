from rest_framework.permissions import BasePermission

class IsAdminRole(BasePermission):
    message = "Solo los administradores pueden acceder a este recurso."

    def has_permission(self, request, view):
        user = request.user
        return user and user.is_authenticated and 'admin' in user.role