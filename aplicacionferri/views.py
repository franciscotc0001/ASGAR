from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import registro_empresa
from django.db.models import Q
# Create your views here.

def inicio(request):
    return render(request,'aplicacionferri/dashboard.html')

def login(request):
    return render(request,'aplicacionferri/login.html')

def registro(request):
    if request.method =='POST':
        nombre_empresa=request.POST.get('empresa')
        correo_empresa=request.POST.get('correo')
        ruc_empresa=request.POST.get('ruc')
        telefono_empresa=request.POST.get('telefono')
        direccion_empresa=request.POST.get('direccion')
        administrador_empresa=request.POST.get('administrador')
        correo_administrador=request.POST.get('correo_admin')
        clave_administrador=request.POST.get('clave_admin')
        repetir_clave=request.POST.get('repetir_clave_admin')

        #crear registro en la tabla
        crear_tabla=registro_empresa(
            empresa=nombre_empresa,
            correo=correo_empresa,
            ruc=ruc_empresa,
            telefono=telefono_empresa,
            direccion=direccion_empresa,
            administrador=administrador_empresa,
            correo_admin=correo_administrador,
            clave_admin=clave_administrador,
            repetir_clave_admin=repetir_clave,
        )
        crear_tabla.save()
        return redirect('panel')

    return render(request,'aplicacionferri/registroempresa.html')

def panel(request):
    buscar=request.GET.get('buscar','').strip()
    llenar_tabla=registro_empresa.objects.all()

    if buscar:
        llenar_tabla=llenar_tabla.filter(
            Q(empresa__icontains=buscar) | Q(ruc__icontains=buscar)
        )

    return render(request,'aplicacionferri/panel_principal.html',{'llenar_tabla':llenar_tabla})

def eliminar(request,id):
    eliminar_registro=get_object_or_404(registro_empresa,id=id)
    eliminar_registro.delete()
    return redirect('panel')

def editar(request,id):
    editar_empresa=get_object_or_404(registro_empresa,id=id)

    if request.method =='POST':
        editar_empresa.empresa=request.POST.get('empresa')
        editar_empresa.correo=request.POST.get('correo')
        editar_empresa.ruc=request.POST.get('ruc')
        editar_empresa.telefono=request.POST.get('telefono')
        editar_empresa.direccion=request.POST.get('direccion')
        editar_empresa.administrador=request.POST.get('administrador')
        editar_empresa.correo_admin=request.POST.get('correo_admin')
        editar_empresa.clave_admin=request.POST.get('clave_admin')
        editar_empresa.repetir_clave_admin=request.POST.get('repetir_clave_admin')

        editar_empresa.save()
        return redirect('panel')
    
    return render(request,'aplicacionferri/editarempresa.html',{'editar_empresa':editar_empresa})