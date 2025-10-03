from django.urls import path
from . import views

urlpatterns = [
    path('users/register/', views.register_view, name='users.register'),
    path('users/login/', views.login_view, name='users.login'),
    path('users/logout/', views.logout_view, name='logout'),
]