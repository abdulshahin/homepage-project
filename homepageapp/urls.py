from .import views
from django.urls import path

urlpatterns = [
    path('',views.home,name='home'),
    path('loginpage',views.loginpage,name='loginpage'),
    path('signup',views.signup,name='signup'),
    path('about',views.about,name='about'),
    
    path('usercreate',views.usercreate,name='usercreate'),
    path('add_login',views.add_login,name='add_login'),
    path('logout',views.logout,name='logout'),
    
    path('adminhome',views.adminhome,name='adminhome')
]