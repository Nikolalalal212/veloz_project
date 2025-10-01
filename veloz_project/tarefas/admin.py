from django.contrib import admin
from .models import Projeto, Tarefa

@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ("nome",)
    search_fields = ("nome",)

@admin.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "projeto", "status", "prioridade", "data_inicio", "data_entrega")
    list_filter = ("status", "prioridade", "projeto")
    search_fields = ("titulo", "descricao")
