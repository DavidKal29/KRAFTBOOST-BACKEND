from rest_framework.permissions import BasePermission

class IsNotAuthenticated(BasePermission):
    message = "No puedes acceder aquí estando logueado."

    def has_permission(self, request, view):
        user = request.user
        return not user or not user.is_authenticated 