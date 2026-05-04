from rest_framework.permissions import BasePermission

class IsSuperAdminRole(BasePermission):
    message = "Solo los super administradores pueden acceder a este recurso."

    def has_permission(self, request, view):
        user = request.user
        return user and user.is_authenticated and user.role == 'superadmin'