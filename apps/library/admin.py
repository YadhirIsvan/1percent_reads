from django.contrib import admin
from .models import Libro, Mentor

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'mentor', 'es_libro_semana')
    search_fields = ('titulo', 'autor')

@admin.register(Mentor)
class MentorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'ocupacion')