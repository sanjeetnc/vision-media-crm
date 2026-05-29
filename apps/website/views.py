from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from apps.clients.models import Client
from apps.projects.models import Project

@login_required(login_url='/accounts/login/')
def home(request):

    total_clients = Client.objects.count()

    active_projects = Project.objects.filter(
        status='Active'
    ).count()

    pending_projects = Project.objects.filter(
        status='Pending'
    ).count()

    completed_projects = Project.objects.filter(
        status='Completed'
    ).count()

    revenue = sum([
        project.budget
        for project in Project.objects.all()
    ])

    recent_projects = Project.objects.select_related(
        'client'
    ).order_by('-created_at')[:5]

    total_projects = Project.objects.count()

    context = {
        'total_clients': total_clients,
        'active_projects': active_projects,
        'pending_projects': pending_projects,
        'completed_projects': completed_projects,
        'total_projects': total_projects,
        'revenue': revenue,
        'recent_projects': recent_projects,
    }

    return render(request, 'dashboard.html', context)