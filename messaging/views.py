from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages as django_messages
from django.db.models import Q
from .models import Message
from .forms import MessageForm


@login_required
def inbox(request):
    """Bandeja de entrada"""
    received = Message.objects.filter(recipient=request.user)
    unread_count = received.filter(is_read=False).count()
    return render(request, 'messaging/inbox.html', {
        'messages_list': received,
        'unread_count': unread_count,
    })


@login_required
def sent_messages(request):
    """Mensajes enviados"""
    sent = Message.objects.filter(sender=request.user)
    return render(request, 'messaging/sent.html', {'messages_list': sent})


@login_required
def message_detail(request, pk):
    """Detalle de un mensaje - marca como leído"""
    message = get_object_or_404(Message, pk=pk)
    if message.recipient != request.user and message.sender != request.user:
        django_messages.error(request, 'No tenés permiso para ver este mensaje.')
        return redirect('messaging:inbox')
    if message.recipient == request.user and not message.is_read:
        message.is_read = True
        message.save()
    return render(request, 'messaging/detail.html', {'message': message})


@login_required
def send_message(request, username=None):
    """Enviar un nuevo mensaje"""
    initial = {}
    if username:
        recipient_user = get_object_or_404(User, username=username)
        initial['recipient'] = recipient_user

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            msg = form.save(commit=False)
            msg.sender = request.user
            msg.save()
            django_messages.success(request, f'Mensaje enviado a {msg.recipient.username}.')
            return redirect('messaging:inbox')
    else:
        form = MessageForm(initial=initial)
    return render(request, 'messaging/send.html', {'form': form})


@login_required
def delete_message(request, pk):
    """Eliminar mensaje propio"""
    message = get_object_or_404(Message, pk=pk)
    if message.recipient != request.user and message.sender != request.user:
        django_messages.error(request, 'No podés eliminar este mensaje.')
        return redirect('messaging:inbox')
    if request.method == 'POST':
        message.delete()
        django_messages.success(request, 'Mensaje eliminado.')
        return redirect('messaging:inbox')
    return render(request, 'messaging/confirm_delete.html', {'message': message})
