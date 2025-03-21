from django.db import models

class Resume(models.Model):
    text = models.TextField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

class ExtractedSkills(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    skills = models.TextField()