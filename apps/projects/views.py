
# Create your views here.
from django.shortcuts import render, redirect
from .models import Project
from apps.clients.models import Client

def project_list(request):

    projects = Project.objects.select_related('client')

    return render(request, 'projects/project_list.html', {
        'projects': projects
    })


def add_project(request):

    clients = Client.objects.all()

    if request.method == 'POST':

        client = Client.objects.get(id=request.POST.get('client'))

        Project.objects.create(
            client=client,
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            status=request.POST.get('status'),
            budget=request.POST.get('budget'),
            project_file=request.FILES.get('project_file'),
        )

        return redirect('project_list')

    return render(request, 'projects/add_project.html', {
        'clients': clients
    })
    
def project_detail(request, project_id):
    
    project = Project.objects.select_related(
        'client'
    ).get(
        id=project_id
    )

    return render(
        request,
        'projects/project_detail.html',
        {
            'project': project
        }
    )