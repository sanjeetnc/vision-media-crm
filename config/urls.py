from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', include('apps.website.urls')),

    path('accounts/', include('apps.accounts.urls')),

    path('clients/', include('apps.clients.urls')),

    path('projects/', include('apps.projects.urls')),

    path('inquiries/', include('apps.inquiries.urls')),
    
    path(
    'portal/',
    include('apps.clientportal.urls')
),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )