from django.contrib import admin
from .models import Lead, Note


class NoteInline(admin.TabularInline):
    model = Note
    extra = 0
    readonly_fields = ('author', 'created_at')


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'source', 'status', 'assigned_to', 'created_at')
    list_filter = ('status', 'source')
    search_fields = ('full_name', 'email', 'phone')
    inlines = [NoteInline]


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('lead', 'author', 'created_at')
    readonly_fields = ('created_at',)