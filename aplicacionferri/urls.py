from django.urls import path
from . import views

urlpatterns = [
    path('inicio/',views.inicio,name='inicio'),
    path('login/',views.login,name='login'),
    path('registro/',views.registro,name='registro'),
    path('panel/',views.panel,name='panel'),
    path('eliminar/<int:id>/',views.eliminar,name='eliminar'),
    path('editar/<int:id>/',views.editar,name='editar'),
]
