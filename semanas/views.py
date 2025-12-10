from django.shortcuts import render, get_object_or_404
from .models import SemanaGestacao

def lista_semanas(request):
    semanas = SemanaGestacao.objects.all()
    return render(request, 'semana/lista.html', {'semanas': semanas})

def detalhe_semana(request, semana):
    semana_obj = get_object_or_404(SemanaGestacao, semana=semana)
    return render(request, 'semana/detalhe.html', {'semana': semana_obj})