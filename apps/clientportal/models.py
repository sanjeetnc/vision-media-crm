# apps/clientportal/models.py

from django.db import models
from apps.projects.models import Project


class Deliverable(models.Model):

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='deliverables'
    )

    title = models.CharField(max_length=255)

    file = models.FileField(
        upload_to='deliverables/'
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title