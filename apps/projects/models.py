from django.db import models
from apps.clients.models import Client

class Project(models.Model):

    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Active', 'Active'),
        ('Completed', 'Completed'),
    )

    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=255)

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    budget = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    project_file = models.FileField(
        upload_to='projects/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title