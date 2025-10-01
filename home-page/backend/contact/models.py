from django.db import models

# Create your models here.
# models.py

from django.db import models

class ContactSubmission(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    questions = models.TextField()
    details = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"Submission from {self.name}"