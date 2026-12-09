from django.shortcuts import render

from rest_framework.generics import CreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import authentication

from accounts.permissions import IsOwner
from task_management.serializers import TaskSerializer
from task_management.models import Task

# Create your views here.
class TaskCreateView(CreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

    serializer_class = TaskSerializer

    def perform_create(self, serializer):

        module = serializer.validated_data["module"]

        if module.course.trainer != self.request.user:

            raise serializer.validation_error("you cannot add tasks into this module")

        serializer.save()

class TaskRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsOwner]

    serializer_class = TaskSerializer

    def get_queryset(self):

        return Task.objects.all()

    def perform_update(self, serializer):

        module = serializer.validated_data.get("module",self.get_object().module)

        if module.course.trainer != self.request.user:

            raise serializer.validation_error("permission denied")

        serializer.save()

        