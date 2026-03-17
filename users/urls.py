from django.urls import path
from django.contrib.auth import views as Viw #class for view form the packeg
from . import views #views in our own directory #both are different



urlpatterns=[
     path('register/',views.register,name='user_register'),
     path('',Viw.LoginView.as_view(template_name='users/login.html'),name='user_login'),
     path('logout/',views.user_logout,name='logout'),

     path('userprofile/',views.userprofile,name='userprofile')

]