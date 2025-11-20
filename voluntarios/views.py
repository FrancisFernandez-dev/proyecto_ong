from django.shortcuts import render, redirect, get_object_or_404
from .models import Voluntario, Evento
from .forms import VoluntarioForm, EventoForm

def inicio(request):
    return render(request, 'voluntarios/inicio.html')

# VOLUNTARIOS
def lista_voluntarios(request):
    voluntarios = Voluntario.objects.all()
    return render(request, 'voluntarios/lista_voluntarios.html', {'voluntarios': voluntarios})

def crear_voluntario(request):
    form = VoluntarioForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_voluntarios')
    return render(request, 'voluntarios/crear_voluntario.html', {'form': form})

def editar_voluntario(request, id):
    voluntario = get_object_or_404(Voluntario, id=id)
    form = VoluntarioForm(request.POST or None, instance=voluntario)
    if form.is_valid():
        form.save()
        return redirect('lista_voluntarios')
    return render(request, 'voluntarios/editar_voluntario.html', {'form': form, 'voluntario': voluntario})

def eliminar_voluntario(request, id):
    voluntario = get_object_or_404(Voluntario, id=id)
    if request.method == "POST":
        voluntario.delete()
        return redirect('lista_voluntarios')
    return render(request, 'voluntarios/eliminar_voluntario.html', {'voluntario': voluntario})

# EVENTOS
def lista_eventos(request):
    eventos = Evento.objects.all()
    return render(request, 'voluntarios/lista_eventos.html', {'eventos': eventos})

def crear_evento(request):
    form = EventoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_eventos')
    return render(request, 'voluntarios/crear_evento.html', {'form': form})

def editar_evento(request, id):
    evento = get_object_or_404(Evento, id=id)
    form = EventoForm(request.POST or None, instance=evento)
    if form.is_valid():
        form.save()
        return redirect('lista_eventos')
    return render(request, 'voluntarios/editar_evento.html', {'form': form, 'evento': evento})

def eliminar_evento(request, id):
    evento = get_object_or_404(Evento, id=id)
    if request.method == "POST":
        evento.delete()
        return redirect('lista_eventos')
    return render(request, 'voluntarios/eliminar_evento.html', {'evento': evento})