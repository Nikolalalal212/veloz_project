from django.db import models
from django.contrib.auth.models import User

class Projeto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    usuarios = models.ManyToManyField(User, related_name="projetos")

    def __str__(self):
        return self.nome


class Tarefa(models.Model):
    PRIORIDADE_CHOICES = [
        ("baixa", "Baixa"),
        ("media", "Média"),
        ("alta", "Alta"),
    ]

    STATUS_CHOICES = [
        ("pendente", "Pendente"),
        ("em_andamento", "Em andamento"),
        ("concluida", "Concluída"),
    ]

    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pendente")
    prioridade = models.CharField(max_length=10, choices=PRIORIDADE_CHOICES, default="media")
    data_inicio = models.DateField()
    data_entrega = models.DateField()

    def __str__(self):
        return f"{self.titulo} ({self.projeto.nome})"
