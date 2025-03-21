from django.urls import path
from .views import ResumeTextView

urlpatterns = [
    path('extract-skills/', ResumeTextView.as_view(), name='extract-skills'),
]