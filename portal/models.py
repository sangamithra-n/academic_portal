from django.db import models
from django.contrib.auth.models import User

class AcademicRequest(models.Model):
    STATUS_CHOICES = [
        ('Submitted', 'Submitted'),
        ('Approved by Mam', 'Approved by Mam'),
        ('Rejected', 'Rejected'),
        ('Completed', 'Completed'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='Submitted')

    approved_file = models.FileField(upload_to='approved_files/', null=True, blank=True)

    def __str__(self):
        return f"{self.title} - {self.status}"