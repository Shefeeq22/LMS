from rest_framework.permissions import BasePermission, SAFE_METHODS


# Trainer permission
class IsOwner(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated
            and request.user.role == "Trainer"
        )

    def has_object_permission(self, request, view, obj):

        if hasattr(obj, "trainer"):

            return obj.trainer == request.user

        elif hasattr(obj, "course"):

            return obj.course.trainer == request.user

        elif hasattr(obj, "module"):

            return obj.module.course.trainer == request.user

        return False


# Student permission
class IsEnrollmentOwner(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user.is_authenticated
            and request.user.role == "Student"
        )

    def has_object_permission(self, request, view, obj):

        return obj.student == request.user


# Review permission
class IsReviewOwnerOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):

        # Everyone authenticated can view reviews
        if request.method in SAFE_METHODS:
            return True

        # Only the student who created the review can modify it
        return (
            request.user.role == "Student"
            and obj.student == request.user
        )