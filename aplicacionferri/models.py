from django.db import models

# Create your models here.

class registro_empresa(models.Model):
    empresa=models.CharField(max_length=500)
    correo=models.EmailField(unique=True)
    ruc=models.CharField(max_length=13,unique=True)
    telefono=models.CharField(max_length=10)
    direccion=models.CharField(max_length=300)
    administrador=models.CharField(max_length=300)
    correo_admin=models.EmailField(unique=True)
    clave_admin=models.CharField(max_length=300)
    repetir_clave_admin=models.CharField(max_length=300)
    fecha_creacion=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.empresa} {self.correo} {self.ruc} {self.telefono} {self.direccion} {self.administrador} {self.correo_admin} {self.clave_admin} {self.repetir_clave_admin}"