from django.shortcuts import render, redirect, get_object_or_404                              
from .models import Alunos
from .forms import AlunosForm

def list_alunos(request):
    alunos = Alunos.objects.all()
    template_name= 'list_alunos.html'
    context = {
                'alunos' : alunos,
    }
        
    return render(request, template_name, context)

def delete_alunos(request, id):
    # pode ser id = pk se eu coloquei pk no url
    aluno = Alunos.objects.get(id=id)
    aluno.delete()
    return redirect('list_alunos')

def create_alunos(request):
    if request.method == 'POST':
        form = AlunosForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect(list_alunos)
    else:
        form = AlunosForm()
        return render(request, 'form_alunos.html', {'form':form})
    

def update_alunos(request, id):
    aluno = get_object_or_404(Alunos, id=id)
    if request.method == 'POST':
        form = AlunosForm(request.POST, instance=aluno)
        if form.is_valid():
            form.save()

        return redirect('list_alunos')
    else:
        form = AlunosForm(instance=aluno)
        return render(request, 'form_alunos.html', {'form': form})