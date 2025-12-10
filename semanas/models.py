from django.db import models

class SemanaGestacao(models.Model):
    numero_semana = models.IntegerField(unique=True)
    tamanho_bebe = models.CharField(max_length=255)
    desenvolvimento = models.TextField()
    sintomas = models.TextField()
    nutrientes = models.TextField()

    def __str__(self):
        return f"Semana {self.numero_semana}"