from django.urls import path
from .views import StudentListCreateView, StudentDeleteView

urlpatterns = [
    path('students/', StudentListCreateView.as_view()),
    path('students/<int:pk>/', StudentDeleteView.as_view()),
]
