from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Projeto, Tarefa
from .forms import ProjetoForm, TarefaForm


class ProjetoListView(LoginRequiredMixin, View):
    def get(self, request):
        
        projetos = Projeto.objects.filter(usuarios=request.user)
        return render(request, "projetos/projeto_list.html", {"projetos": projetos})

class ProjetoCreateView(LoginRequiredMixin, View):
    def get(self, request):
        form = ProjetoForm()
        return render(request, "projetos/projeto_form.html", {"form": form})

    def post(self, request):
        form = ProjetoForm(request.POST)
        if form.is_valid():
            projeto = form.save()
            
            projeto.usuarios.add(request.user)
            return redirect("projeto_list")
        
        print(form.errors)
        return render(request, "projetos/projeto_form.html", {"form": form})

class ProjetoUpdateView(LoginRequiredMixin, View):
    def get(self, request, pk):
        projeto = get_object_or_404(Projeto, pk=pk, usuarios=request.user)
        form = ProjetoForm(instance=projeto)
        return render(request, "projetos/projeto_form.html", {"form": form, "projeto": projeto})

    def post(self, request, pk):
        projeto = get_object_or_404(Projeto, pk=pk, usuarios=request.user)
        form = ProjetoForm(request.POST, instance=projeto)
        if form.is_valid():
            form.save()
            return redirect("projeto_list")
        print(form.errors)
        return render(request, "projetos/projeto_form.html", {"form": form, "projeto": projeto})

class ProjetoDeleteView(LoginRequiredMixin, View):
    def get(self, request, pk):
        projeto = get_object_or_404(Projeto, pk=pk, usuarios=request.user)
        return render(request, "projetos/projeto_confirm_delete.html", {"projeto": projeto})

    def post(self, request, pk):
        projeto = get_object_or_404(Projeto, pk=pk, usuarios=request.user)
        projeto.delete()
        return redirect("projeto_list")



class TarefaListView(LoginRequiredMixin, View):
    def get(self, request, projeto_id):
        projeto = get_object_or_404(Projeto, id=projeto_id, usuarios=request.user)
        tarefas = projeto.tarefa_set.all()
        return render(request, "tarefas/tarefa_list.html", {"projeto": projeto, "tarefas": tarefas})

class TarefaCreateView(LoginRequiredMixin, View):
    def get(self, request, projeto_id):
        projeto = get_object_or_404(Projeto, id=projeto_id, usuarios=request.user)
        form = TarefaForm()
        return render(request, "tarefas/tarefa_form.html", {"form": form, "projeto": projeto})

    def post(self, request, projeto_id):
        projeto = get_object_or_404(Projeto, id=projeto_id, usuarios=request.user)
        form = TarefaForm(request.POST)
        if form.is_valid():
            tarefa = form.save(commit=False)
            tarefa.projeto = projeto  
            tarefa.save()
            return redirect("tarefa_list", projeto_id=projeto.id)
        print(form.errors)
        return render(request, "tarefas/tarefa_form.html", {"form": form, "projeto": projeto})

class TarefaUpdateView(LoginRequiredMixin, View):
    def get(self, request, projeto_id, pk):
        projeto = get_object_or_404(Projeto, id=projeto_id, usuarios=request.user)
        tarefa = get_object_or_404(Tarefa, pk=pk, projeto=projeto)
        form = TarefaForm(instance=tarefa)
        return render(request, "tarefas/tarefa_form.html", {"form": form, "projeto": projeto})

    def post(self, request, projeto_id, pk):
        projeto = get_object_or_404(Projeto, id=projeto_id, usuarios=request.user)
        tarefa = get_object_or_404(Tarefa, pk=pk, projeto=projeto)
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            return redirect("tarefa_list", projeto_id=projeto.id)
        print(form.errors)
        return render(request, "tarefas/tarefa_form.html", {"form": form, "projeto": projeto})

class TarefaDeleteView(LoginRequiredMixin, View):
    def get(self, request, projeto_id, pk):
        projeto = get_object_or_404(Projeto, id=projeto_id, usuarios=request.user)
        tarefa = get_object_or_404(Tarefa, pk=pk, projeto=projeto)
        return render(request, "tarefas/tarefa_confirm_delete.html", {"tarefa": tarefa, "projeto": projeto})

    def post(self, request, projeto_id, pk):
        projeto = get_object_or_404(Projeto, id=projeto_id, usuarios=request.user)
        tarefa = get_object_or_404(Tarefa, pk=pk, projeto=projeto)
        tarefa.delete()
        return redirect("tarefa_list", projeto_id=projeto.id)
