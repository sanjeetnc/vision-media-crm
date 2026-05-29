from django.urls import path
from .views import inquiry_list, create_inquiry

urlpatterns = [
    path('', inquiry_list, name='inquiry_list'),
    path('new/', create_inquiry, name='create_inquiry'),
]