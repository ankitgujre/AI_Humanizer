from django.contrib import admin
from .models import HumanizedText

@admin.register(HumanizedText)
class HumanizedTextAdmin(admin.ModelAdmin):
    list_display = ('user', 'tone', 'length_type', 'created_at')
    list_filter = ('tone', 'length_type', 'created_at')
    search_fields = ('user__username', 'original_text', 'humanized_text')
