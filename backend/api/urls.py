from django.urls import path
from . import views

urlpatterns = [
    path('nodes/delete/<int:pk>/', views.NoteDelete.as_view(), name="delete-note")
]