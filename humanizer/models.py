from django.db import models
from django.contrib.auth.models import User

class HumanizedText(models.Model):
    TONE_CHOICES = [
        ('simple', 'Simple English'),
        ('professional', 'Professional'),
        ('friendly', 'Friendly'),
        ('student', 'Student-friendly'),
        ('formal', 'Formal'),
    ]

    LENGTH_CHOICES = [
        ('short', 'Short'),
        ('medium', 'Medium'),
        ('detailed', 'Detailed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conversions')
    original_text = models.TextField()
    humanized_text = models.TextField()
    tone = models.CharField(max_length=20, choices=TONE_CHOICES, default='simple')
    length_type = models.CharField(max_length=20, choices=LENGTH_CHOICES, default='medium')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
