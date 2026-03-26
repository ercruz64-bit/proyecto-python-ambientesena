from django.contrib import messages
from django.db import connection
from django.shortcuts import render, redirect
from AmbienteSena.Models.ambiente import Ambiente

def RegistrarAmbiente(request):
    if request.method == 'POST':
        ###Validarcio de datos del frontend###
        if request.POST.get('nombre') and request.POST.get('tipo') and request.POST.get('observacion'):
            try: 
                ambiente = Ambiente()
                ###DEFINICION VARIABLES###
                ambiente.NombreAmbiente = request.POST.get('nombre')
                ambiente.TipoAmbiente = request.POST.get('tipo')
                ambiente.Observaciones = request.POST.get('observacion')
                ambiente.save()
                messages.success(request, "Ambiente de Formación Registrado Correctamente")
            except Exception as e:
                messages.error(request, "Ocurrio un error en el sistema. Intenlo mas tarde")
            return redirect('/Ambientes/ListarAmbientes')
    else:
        return render(request,'Ambientes/RegistrarAmbiente.html')
    
###CONSULTAR AMBIENTES DE FORMACION####
def ListarAmbientes(request):
    try:
        listadoAmbientes = Ambiente.objects.all().order_by('-id')
        return render(request, 'Ambientes/ListarAmbientes.html',{'ambientes':listadoAmbientes})
    except Exception as e:
        messages.error(request,"Ocurrio un error en el sistema")
        return render(request, 'Ambientes/ListarAmbientes.html')
    return render(request, 'Ambientes/ListarAmbientes.html',
                  {'ambientes':listadoAmbientes})

##ELIMINAR UN AMBIENTE DE FORMACION EN EL SISTEMA###
def EliminarAmbiente(request):
    if request.method == 'POST':
        try:
            ambiente = Ambiente.objects.get(id = request.POST.get('id'))
            ambiente.delete()
            messages.success(request, "Ambiente de Formación Eliminado Correctamente")
        except Exception as e:
            messages.error(request, "Ocurrio un error en el sistema: {{ e }}")
        return redirect('/Ambientes/ListarAmbientes')
    
###EDITAR UN AMBIENTE DE FORMACION###
def ActualizarAmbiente(request, id_ambiente):
    if request.method == 'POST':
        try:
            ambiente = Ambiente()
            ambiente = Ambiente.objects.get(id=id_ambiente)
            ###DEFINICION VARIABLES###
            ambiente.NombreAmbiente = request.POST.get('nombre')
            ambiente.TipoAmbiente = request.POST.get('tipo')
            ambiente.Observaciones = request.POST.get('observacion')
            ambiente.save()
            messages.success(request,"Ambiente Actualizado Correctamente")
        except Exception as e:
            messages.error(request,"Surgio un error en el sitema. Pruebe mas tarde")
        return redirect('/Ambientes/ListarAmbientes')
    else:
        try:
            ambiente = Ambiente.objects.filter(id = id_ambiente)
            return render(request, 'Ambientes/ActualizarAmbiente.html',{'ambiente': ambiente})
        except Exception as e:
            messages.error(request,"Error en el sistema")
            return redirect('/Ambientes/ListarAmbientes')
