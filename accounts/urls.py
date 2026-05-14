from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('registro/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('perfil/', views.ProfileView.as_view(), name='profile'),
    path('perfil/editar/', views.profile_update, name='profile_update'),
    path('perfil/cambiar-password/', views.change_password, name='change_password'),
]
