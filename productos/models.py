from django.db import models

class Mascota(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50)
    edad = models.IntegerField()
    descripcion = models.TextField()
    foto = models.CharField(max_length=255)  # puedes usar URL o path a imagen
    fundacion_id = models.IntegerField()

    class Meta:
        db_table = 'mascota'  # para que Django use tu tabla existente

    def __str__(self):
        return self.nombre
