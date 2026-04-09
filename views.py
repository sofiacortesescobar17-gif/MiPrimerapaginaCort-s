from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Mensaje
from .forms import MensajeForm


@login_required
def bandeja_entrada(request):
    mensajes_recibidos = Mensaje.objects.filter(
        destinatario=request.user
    ).order_by('-fecha')
    no_leidos = mensajes_recibidos.filter(leido=False).count()
    return render(request, 'mensajes/bandeja.html', {
        'mensajes': mensajes_recibidos,
        'no_leidos': no_leidos,
    })


@login_required
def enviados(request):
    mensajes_enviados = Mensaje.objects.filter(
        remitente=request.user
    ).order_by('-fecha')
    return render(request, 'mensajes/enviados.html', {'mensajes': mensajes_enviados})


@login_required
def leer_mensaje(request, pk):
    mensaje = get_object_or_404(Mensaje, pk=pk)
    # Solo puede leerlo el destinatario o el remitente
    if mensaje.destinatario != request.user and mensaje.remitente != request.user:
        messages.error(request, 'No tenés permiso para ver este mensaje.')
        return redirect('bandeja_entrada')
    if mensaje.destinatario == request.user and not mensaje.leido:
        mensaje.leido = True
        mensaje.save()
    return render(request, 'mensajes/leer.html', {'mensaje': mensaje})


@login_required
def enviar_mensaje(request):
    if request.method == 'POST':
        form = MensajeForm(request.POST, user=request.user)
        if form.is_valid():
            mensaje = form.save(commit=False)
            mensaje.remitente = request.user
            mensaje.save()
            messages.success(request, f'✅ Mensaje enviado a {mensaje.destinatario.username}.')
            return redirect('bandeja_entrada')
    else:
        form = MensajeForm(user=request.user)
    return render(request, 'mensajes/enviar.html', {'form': form})


@login_required
def eliminar_mensaje(request, pk):
    mensaje = get_object_or_404(Mensaje, pk=pk)
    if mensaje.destinatario != request.user and mensaje.remitente != request.user:
        messages.error(request, 'No tenés permiso.')
        return redirect('bandeja_entrada')
    if request.method == 'POST':
        mensaje.delete()
        messages.success(request, '🗑️ Mensaje eliminado.')
        return redirect('bandeja_entrada')
    return render(request, 'mensajes/confirmar_eliminar.html', {'mensaje': mensaje})
