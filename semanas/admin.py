from django.contrib import admin
from .models import SemanaGestacao

admin.site.register(SemanaGestacao)
class SemanaInfoAdmin(admin.ModelAdmin):
    list_display = ('semana', 'tamanho_bebe')
    search_fields = ('semana', 'nutrientes', 'tamanho_bebe')