from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('servicios/', views.servicios, name='servicios'),
    path('nosotros/', views.nosotros, name='nosotros'),
    path('contratos/', views.contratos, name='contratos'),
    path('contacto/', views.contacto, name='contacto'),
    path('operador/', views.operador, name='operador'),
    path('operador/login/', auth_views.LoginView.as_view(template_name='volcan/login.html'), name='login'),
    path('operador/logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]
