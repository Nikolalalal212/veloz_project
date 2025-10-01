from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect


def home_redirect(request):
    if request.user.is_authenticated:
        return redirect('projeto_list')  
    else:
        return redirect('login') 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_redirect, name='home'), 
    path('contas/', include('contas.urls')),  
    path('projetos/', include('tarefas.urls')),
    path('', include('tarefas.urls')),  
    path('contas/', include('django.contrib.auth.urls')),  
]
