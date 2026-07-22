from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.log_in, name='login'),
    path('sign_up/', views.sign_up, name='sign-up'),
    path('logout/', views.logout_view, name='logout'),
    path('reset_password/', views.reset_password, name='reset_password'),
]