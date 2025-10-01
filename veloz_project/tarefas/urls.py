from django.urls import path
from .views import (
    ProjetoListView,
    ProjetoCreateView,
    ProjetoUpdateView,
    ProjetoDeleteView,
    TarefaListView,
    TarefaCreateView,
    TarefaUpdateView,
    TarefaDeleteView,
)

urlpatterns = [
    path('projetos/', ProjetoListView.as_view(), name='projeto_list'),
    path('projetos/novo/', ProjetoCreateView.as_view(), name='projeto_create'),
    path('projetos/<int:pk>/editar/', ProjetoUpdateView.as_view(), name='projeto_update'),
    path('projetos/<int:pk>/deletar/', ProjetoDeleteView.as_view(), name='projeto_delete'),

    path('projetos/<int:projeto_id>/tarefas/', TarefaListView.as_view(), name='tarefa_list'),
    path('projetos/<int:projeto_id>/tarefas/novo/', TarefaCreateView.as_view(), name='tarefa_create'),
    path('projetos/<int:projeto_id>/tarefas/<int:pk>/editar/', TarefaUpdateView.as_view(), name='tarefa_update'),
    path('projetos/<int:projeto_id>/tarefas/<int:pk>/deletar/', TarefaDeleteView.as_view(), name='tarefa_delete'),
]
