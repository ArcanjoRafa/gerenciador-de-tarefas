from django.db import models
from django.conf import settings

class Tarefa(models.Model):
    nome = models.CharField(max_length=100)
    contexto = models.TextField()
    data_inicio = models.DateField()
    data_fim = models.DateField()
    concluida = models.BooleanField(default=False)
    data_conclusao = models.DateField(null=True, blank=True)

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tarefas'
    )

    def __str__(self):
        return f"{self.nome} -- {self.usuario}"


