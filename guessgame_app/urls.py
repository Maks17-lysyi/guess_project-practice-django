from django.urls import path
from . import views

urlpatterns = [
    path('', views.guess_view, name='guess_home'),
]
