from django.contrib import admin
from .models import Producto

admin.site.site_header = "Panel de Administración - API REST"
admin.site.site_title = "Admin Evaluación 4"
admin.site.index_title = "Bienvenido a la Gestión del Sistema"

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'categoria', 'precio', 'stock')
    search_fields = ('nombre', 'categoria')
    list_filter = ('categoria',)

# Register your models here.
