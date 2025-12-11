from django.db import models

# 1. Nuevo modelo solo para datos del estudiante
class Estudiante(models.Model):
    nombre_completo = models.CharField(max_length=150)
    documento_id = models.CharField(max_length=20, unique=True, verbose_name="Cédula/Matrícula")

    def __str__(self):
        return self.nombre_completo

# 2. Modelo de Calificación modificado
class RegistroCalificacion(models.Model):
    asignatura = models.CharField(max_length=100)
    nota_obtenida = models.DecimalField(max_digits=4, decimal_places=2)
    fecha_evaluacion = models.DateField()
    
    # AHORA apuntamos al modelo Estudiante, NO al User de Django
    alumno = models.ForeignKey(Estudiante, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.asignatura} - {self.nota_obtenida}"