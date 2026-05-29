from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Inquiry

@login_required(login_url='/accounts/login/')
def inquiry_list(request):

    inquiries = Inquiry.objects.all().order_by('-created_at')

    return render(request, 'inquiries/inquiry_list.html', {
        'inquiries': inquiries
    })


def create_inquiry(request):

    if request.method == 'POST':

        Inquiry.objects.create(
            name=request.POST.get('name'),
            business=request.POST.get('business'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            message=request.POST.get('message'),
        )

        return redirect('/')

    return render(request, 'inquiries/create_inquiry.html')