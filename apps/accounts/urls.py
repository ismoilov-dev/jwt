from django.urls import path
from .views import *

urlpatterns = [
    path('register/', RegisterCreateApiView.as_view()),
    path('login/', LoginView.as_view()),
    path('profile/', UserListApiView.as_view())
    
]