from django.shortcuts import render
from .models import Pessoas

def index(request):
    pessoas = Pessoas.objects.all()
    template_name = 'list_pessoas.html'
    context = {
        'pessoas' : pessoas,
    }
    return render(request, template_name, context)
                
