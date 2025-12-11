from django.urls import path
from . import views

urlpatterns = [
    # Mapeo según la imagen:
    path('calificaciones/', views.listar_calificaciones, name='listar'),
    path('calificaciones/registrar/', views.registrar_calificacion, name='registrar'),
]