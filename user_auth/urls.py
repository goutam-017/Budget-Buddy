from django.urls import path

from .views import  *

urlpatterns = [
    path('', default,name='default'),
    path('login/',login_,name='login_'),
    path('register/',register,name='register'),
    path('profile/',profile,name='profile'),
    path('logout_/',logout_,name='logout_'),
    path('newpass/',newpass,name='newpass'),

    path('forget_pass/',forget_pass,name='forget_pass'),
    path('resetpass/',resetpass,name='resetpass'),
    path('e_f_profile/',e_f_profile,name='e_f_profile')
]