from django.shortcuts import render

from rest_framework.generics import ListCreateAPIView
from rest_framework import authentication

from accounts.permissions import IsEnrollmentOwner
from enrollment.serializers import EnrollmentSerializer
from enrollment.models import Enrollment

# Create your views here.
class EnrollmentListCreateView(ListCreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsEnrollmentOwner]

    serializer_class = EnrollmentSerializer

    def get_queryset(self):

        return Enrollment.objects.filter(student = self.request.user)

    def perform_create(self, serializer):
        
        serializer.save(student = self.request.user)

