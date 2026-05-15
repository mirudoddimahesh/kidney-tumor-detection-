from django.contrib import admin
from .models import Algorithm


@admin.register(Algorithm)
class AlgorithmAdmin(admin.ModelAdmin):
    """
    Admin configuration for Algorithm model
    """

    list_display = (
        'name',
        'algorithm_type',
        'module',
        'is_active',
        'created_at',
    )

    list_filter = (
        'module',
        'is_active',
    )

    search_fields = (
        'name',
        'algorithm_type',
        'description',
    )

    ordering = (
        'module',
        'name',
    )
