from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Prenda
from .forms import PrendaForm


@login_required(login_url='login_web')
def inicio(request):
    return render(request, 'prendas/inicio.html')


@login_required(login_url='login_web')
def lista_prendas(request):
    prendas = Prenda.objects.all()
    return render(request, 'prendas/lista.html', {'prendas': prendas})


@login_required(login_url='login_web')
def crear_prenda(request):
    if request.method == 'POST':
        form = PrendaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_prendas')
    else:
        form = PrendaForm()

    return render(request, 'prendas/formulario.html', {
        'form': form,
        'titulo': 'Agregar prenda'
    })


@login_required(login_url='login_web')
def editar_prenda(request, id):
    prenda = get_object_or_404(Prenda, id=id)

    if request.method == 'POST':
        form = PrendaForm(request.POST, instance=prenda)
        if form.is_valid():
            form.save()
            return redirect('lista_prendas')
    else:
        form = PrendaForm(instance=prenda)

    return render(request, 'prendas/formulario.html', {
        'form': form,
        'titulo': 'Editar prenda'
    })


@login_required(login_url='login_web')
def eliminar_prenda(request, id):
    prenda = get_object_or_404(Prenda, id=id)

    if request.method == 'POST':
        prenda.delete()
        return redirect('lista_prendas')

    return render(request, 'prendas/confirmar_eliminar.html', {
        'prenda': prenda
    })
