"""
URL configuration for lms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import UserCreateView
from rest_framework.authtoken.views import ObtainAuthToken
from accounts.views import AuthUserDetailView
from accounts.views import TrainerProfileRetrieveUpdateView
from education.views import CourseListCreateView
from education.views import CourseRetrieveUpdateView
from education.views import ModuleCreateView
from education.views import ModuleRetrieveUpdateDeleteView
from education.views import LessonCreateView
from education.views import LessonRetrieveUpdateDeleteView
from enrollment.views import EnrollmentListCreateView
from review.views import ReviewListCreateView,ReviewRetrieveUpdateDeleteView
from task_management.views import TaskCreateView,TaskRetrieveUpdateDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/register/',UserCreateView.as_view()),
    path('accounts/token/',ObtainAuthToken.as_view()),
    path('accounts/me/',AuthUserDetailView.as_view()),
    path('trainer/profile/<int:pk>/',TrainerProfileRetrieveUpdateView.as_view()),
    path('courses/',CourseListCreateView.as_view()),
    path('courses/<int:pk>/',CourseRetrieveUpdateView.as_view()),
    path('courses/<int:pk>/modules/',ModuleCreateView.as_view()),
    path('modules/<int:pk>/',ModuleRetrieveUpdateDeleteView.as_view()),
    path('modules/<int:pk>/lessons/',LessonCreateView.as_view()),
    path('lessons/<int:pk>/',LessonRetrieveUpdateDeleteView.as_view()),
    path('enroll/',EnrollmentListCreateView.as_view()),
    path('reviews/',ReviewListCreateView.as_view()),
    path('reviews/<int:pk>/',ReviewRetrieveUpdateDeleteView.as_view()),
    path('task/sub/',TaskCreateView.as_view()),
    path('task/sub/<int:pk>/',TaskRetrieveUpdateDeleteView.as_view()),
]
