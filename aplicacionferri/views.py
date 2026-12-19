from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
# Create your views here.

def inicio(request):
    return render(request,'aplicacionferri/dashboard.html')

def login(request):
    return render(request,'aplicacionferri/login.html')

def registro(request):
    return render(request,'aplicacionferri/registroempresa.html')

def panel(request):
    return render(request,'aplicacionferri/panel_principal.html')