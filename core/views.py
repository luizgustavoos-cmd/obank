from django.shortcuts import render, redirect
from django.contrib.auth.models import User
import os


def login_view(request):
	"""Render a simple login page (no authentication handling yet)."""
	return render(request, 'login.html')


def register_view(request):
	"""Render and handle a simple registration page.

	- creates a normal user by default
	- if the POST contains a correct `admin_code` matching the
	  environment variable `ADMIN_REGISTRATION_CODE`, the created user
	  will be marked `is_staff=True` and `is_superuser=True` (admin).

	Note: For production do NOT allow open admin registration; use a
	secure invite flow or create admins via `createsuperuser`.
	"""
	context = { 'errors': [] }
	if request.method == 'POST':
		fullname = request.POST.get('fullname', '').strip()
		email = request.POST.get('email', '').strip().lower()
		password = request.POST.get('password')
		password2 = request.POST.get('password2')
		admin_code = request.POST.get('admin_code', '').strip()

		if not email or not password:
			context['errors'].append('Email e senha são obrigatórios.')
		if password != password2:
			context['errors'].append('As senhas não conferem.')
		if User.objects.filter(username=email).exists():
			context['errors'].append('Já existe um usuário com esse e-mail.')

		if not context['errors']:
			is_admin = False
			secret = os.environ.get('ADMIN_REGISTRATION_CODE')
			if secret and admin_code and admin_code == secret:
				is_admin = True

			user = User.objects.create_user(username=email, email=email, password=password)
			# store full name if provided
			if fullname:
				user.first_name = fullname
			if is_admin:
				user.is_staff = True
				user.is_superuser = True
			user.save()
			return redirect('login')

	return render(request, 'register.html', context)
