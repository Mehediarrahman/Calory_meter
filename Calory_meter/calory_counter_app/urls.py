from django.urls import path
from .views import *


urlpatterns = [
    path('register/', registerPage, name="register"),
    path('login/', loginPage, name="login"),
    path('logout/', logoutPage, name="logout"),
    path('profile/', profilePage, name="profile"),
    
    
    path('', dashboardPage, name="dashboard"),
    path('consumed/', consumedPage, name="consumed"),
]
