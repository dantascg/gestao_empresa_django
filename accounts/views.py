from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect 
from .models import Pessoa, Endereco


# Create your views here.

def profile_view(request):
    try:
          pessoa = Pessoa.objects.get(usuario=request.user)
          endereco = Endereco.objects.filter(moradores=pessoa).first()
    except Pessoa.DoesNotExist:
        pessoa = None
        endereco = None
    
    context = {
        'user': request.user,      # Dados nativos (username, email)
        'pessoa': pessoa,          # Seus dados personalizados (CPF, etc.)
        'endereco': endereco,      # O endereço
        }
    return render(request, 'accounts/profile.html', context)


def esta_no_grupo(user, groups):
     if user.is_superuser:
          return True
     return user.groups.filter(name__in=groups).exists()
    
def is_admin_or_superuser(user):
    return esta_no_grupo(user, ['Administrador'])

def is_gerente_or_superuser(user):
    return esta_no_grupo(user, ['Gerente'])


def is_membro_simples(user):
    return esta_no_grupo(user, ['Membro Simples'])

def index(request):

    return render(request, 'index.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('usuario')
        password = request.POST.get('senha')

        print(f"Username: {username}, Password: {password}")
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Bem-vindo, {user.username}!')

             # 🚨 LINHA DE DEBUG:
            print(f"{user.groups.all()}")
            # --------------------

            if user.is_superuser:
                return redirect('admin:index')
            
            elif user.groups.filter(name='Administrador').exists():
                    return redirect ('admins')
            
            elif user.groups.filter(name='Gerente').exists():
                    return redirect ('gerencia')
            
            else:
                return redirect('membros')
            
        
            # premisao_grupos = user.get_group_permissions()
            # print(premisao_grupos)

        else:
            messages.error(request, 'Usuário ou senha inválidos.')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return HttpResponseRedirect('/login/')


def home_view(request):
    return render(request, 'accounts/home.html')

@user_passes_test(is_gerente_or_superuser)
def gerencia_view(request):
    return render(request, 'accounts/gerencia.html')

@login_required
def membros_view(request):
    return render(request, 'accounts/membros.html')

@user_passes_test(is_admin_or_superuser)
def admins_view(request):
    return render(request, 'accounts/admins.html')