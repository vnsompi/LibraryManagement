
from rest_framework.permissions import BasePermission, SAFE_METHODS


class BookPermission(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user.is_authenticated:
            return False

        # Student → lecture seule
        if user.role == 'student' and request.method not in SAFE_METHODS:
            return False

        # Teacher & SchoolAdmin → tout permis
        if user.role in ['teacher', 'school_admin']:
            return True

        return False

