from rest_framework import permissions


class ProductPermissionMixin:
    """Reusable permission setup for views that work with Product records."""

    permission_classes = [permissions.DjangoModelPermissionsOrAnonReadOnly]


class IsStaffOrReadOnly(permissions.BasePermission):
    """Anyone can read. Only staff users can create, update or delete."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:  # GET, HEAD, OPTIONS
            return True
        return bool(request.user and request.user.is_staff)
