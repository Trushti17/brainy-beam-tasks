from rest_framework.permissions import SAFE_METHODS, BasePermission


class StaffCanWriteOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        del view
        return request.method in SAFE_METHODS or (
            request.user.is_authenticated and request.user.is_staff
        )
