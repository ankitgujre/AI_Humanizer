from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Main pages
    path('', views.home, name='index'),
    path('about/', views.about, name='about'),
    
    # Auth
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='humanizer/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Dashboard & Features
    path('dashboard/', views.dashboard, name='dashboard'),
    path('humanizer/', views.humanizer, name='humanizer'),
    path('history/', views.history, name='history'),
    path('history/delete/<int:pk>/', views.delete_history, name='delete_history'),
    path('history/clear/', views.clear_history, name='clear_history'),
    path('profile/', views.profile, name='profile'),
]
