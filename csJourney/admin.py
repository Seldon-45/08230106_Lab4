from django.contrib import admin # type: ignore
from .models import LearningEntry

@admin.register(LearningEntry)
class LearningEntryAdmin(admin.ModelAdmin):
    list_display = ('title', 'date')
