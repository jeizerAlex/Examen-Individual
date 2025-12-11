from django.contrib import admin
from .models import Estudiante, RegistroCalificacion

# Esto hace que las tablas aparezcan en el panel azul
admin.site.register(Estudiante)
admin.site.register(RegistroCalificacion)