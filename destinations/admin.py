from django.contrib import admin
from .models import Destination

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('nom', 'pays', 'prix_depart', 'promotion', 'date_creation')
    list_filter = ('type_voyage', 'promotion')
    search_fields = ('nom', 'pays')