from django import forms
from .models import Alunos

class AlunosForm(forms.ModelForm):                                     
    class Meta:
        model = Alunos
        fields = '__all__'
        # 3 esquemas no campo, ou quero todos os campos ,
        # TODOS '__all__' 
        # Só quero 2 de 50 (exemplo)  fields = ['nome', 'data_nascimento'] LISTA COM OS CAMPOS
        # só não quero um  exclude = ['email'] LISTA COM OS CAMPOS QUE NÃO QUER             