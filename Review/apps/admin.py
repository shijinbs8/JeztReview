from django.contrib import admin
from .models import Design, DesignFeedback

@admin.register(Design)
class DesignAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')

@admin.register(DesignFeedback)
class DesignFeedbackAdmin(admin.ModelAdmin):
    list_display = ('design', 'name', 'created_at')
