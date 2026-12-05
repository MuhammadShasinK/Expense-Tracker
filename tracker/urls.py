from django.urls import path
from .views import *

urlpatterns = [
    path('home/',dashboard, name='dashboard'),
    path('register/',register, name='register'),
    path('login/',user_login, name='login'),
    path('logout/',user_logout, name='logout'),
    path('add/',add_expense, name='add_expense'),
    path('edit/<int:id>',edit_expense, name='edit_expense'),
    path('delete/<int:id>',delete_expense, name='delete_expense'),
]
