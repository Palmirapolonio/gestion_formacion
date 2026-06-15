from django.contrib import admin
from .models import Curso
@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = (
        'nombre',
        'profesor',
        'fecha_inicio',
        'fecha_fin',
        'plazas',
        'activo',
    )
    search_fields = (
        'nombre',
        'descripcion',
        'profesor__usuario__first_name',
        'profesor__usuario__last_name',
    )
    list_filter = (
        'activo',
        'fecha_inicio',
    )
    ordering = (
        'nombre',
    )