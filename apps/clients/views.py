from django.shortcuts import render, redirect
from .models import Client

def client_list(request):

    clients = Client.objects.all()

    return render(request, 'clients/client_list.html', {
        'clients': clients
    })


def add_client(request):

    if request.method == 'POST':

        Client.objects.create(
            name=request.POST.get('name'),
            company=request.POST.get('company'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
        )

        return redirect('client_list')

    return render(request, 'clients/add_client.html')