from rest_framework import serializers
from .models import Resume, ExtractedSkills

class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = ['id', 'text', 'uploaded_at']

class ExtractedSkillsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExtractedSkills
        fields = ['id', 'resume', 'skills']