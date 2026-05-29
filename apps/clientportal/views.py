from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from apps.clients.models import Client
from apps.projects.models import Project


@login_required
def client_dashboard(request):

    try:
        client = Client.objects.get(user=request.user)

        projects = Project.objects.filter(
            client=client
        )

    except Client.DoesNotExist:

        return render(
            request,
            'clientportal/no_access.html'
        )

    return render(
        request,
        'clientportal/dashboard.html',
        {
            'client': client,
            'projects': projects,
        }
    )