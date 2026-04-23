from django.urls import path
from .views import resolver_puzzle

urlpatterns = [
    path('resolver/', resolver_puzzle),
]