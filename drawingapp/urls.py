from django.urls import path
from . import views

urlpatterns = [
    path('', views.drawing_home, name='drawing_home'),
]