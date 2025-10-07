from django.urls import path
from .views import login_view, index, logout_view, home_view, gerencia_view, membros_view, admins_view, profile_view

urlpatterns = [
    path('', index, name='index'),
    path('home/', home_view, name='home'),
    path('gerencia/', gerencia_view, name='gerencia'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('membros/', membros_view, name='membros'),
    path('admins/', admins_view, name='admins'),
    path('profile/', profile_view, name='profile')
]