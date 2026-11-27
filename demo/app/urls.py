from django.urls import path
from app import views
from django.contrib.auth import views as auth_views
from .views import *

urlpatterns = [
    path('', views.HomeView.as_view(), name='index'),
    path('register/', views.MyRegistrationView.as_view(), name='register'),
    path('login/', auth_views.LoginView.as_view(template_name="login.html"), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('transport/', views.TransportListView.as_view(), name='transport'),
    path('application/', views.ApplicationView.as_view(), name='application'),
]