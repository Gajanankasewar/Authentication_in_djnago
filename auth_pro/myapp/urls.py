from django.contrib import admin
from django.urls import path,include

from .import views
urlpatterns = [
    path('',views.home),
    path('reg/',views.reg),
    path('profilesave/',views.profilesave),
    path('signin/',views.signin),
    path('signcheck/',views.signcheck),
    path('signout/',views.signout),
    path('reset/',views.reset),
    path('reset_pass/',views.reset_pass),
]
