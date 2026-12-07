
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsOwnerOrReadOnly(BasePermission):
    """
    Allow everyone to read an object.

    Only the owner can update or delete it.
    """

    def has_object_permission(self, request, view, obj):

        # Anyone can read.
        if request.method in SAFE_METHODS:
            return True

        # Only the owner can edit or delete.
        return obj.user == request.user
