from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
import os


def cliente_inicio_view(request):
    """Render a basic client confirmation page."""
    return render(request, 'cliente_inicio.html')


def login_view(request):
    """Handle login and redirect to client page if successful."""
    context = { 'errors': [] }
    if request.method == 'POST':
        email = request.POST.get('username', '').strip().lower()
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('cliente_inicio')
        else:
            context['errors'].append('Credenciais inválidas. Por favor, tente novamente.')

    return render(request, 'login.html', context)


def register_view(request):
    """Handle registration and redirect to login page if successful."""
    context = { 'errors': [] }
    if request.method == 'POST':
        fullname = request.POST.get('fullname', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        phone = request.POST.get('phone', '').strip()

        if not email or not password or not phone:
            context['errors'].append('Email, senha e número de telefone são obrigatórios.')
        if password != password2:
            context['errors'].append('As senhas não conferem.')
        if User.objects.filter(username=email).exists():
            context['errors'].append('Já existe um usuário com esse e-mail.')

        if not context['errors']:
            user = User.objects.create_user(username=email, email=email, password=password)
            if fullname:
                user.first_name = fullname
            user.save()
            return redirect('login')

    return render(request, 'register.html', context)
