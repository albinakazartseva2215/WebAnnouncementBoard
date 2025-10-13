from rest_framework import permissions


class IsAdmin(permissions.BasePermission):
    """Доступ для администраторов"""

    def has_permission(self, request, view):
        return request.user.groups.filter(name='Admin').exists()


class IsUser(permissions.BasePermission):
    """Разрешает доступ только пользователю (автору)"""

    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'author'):
            return obj.author == request.user
        return False
