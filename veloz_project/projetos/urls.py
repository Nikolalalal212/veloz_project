from django.urls import path
from django.http import HttpResponse

def projeto_list_view(request):
    return HttpResponse("Lista de projetos (placeholder)")

urlpatterns = [
    path('', projeto_list_view, name='projeto_list'),
]
