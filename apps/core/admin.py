from django.contrib import admin
from apps.core.models import SiteInfo
# Register your models here.

@admin.register(SiteInfo)
class SiteInfoAdmin(admin.ModelAdmin):
    list_display = ('title', 'phone_number')
    search_fields = ('title', 'phone_number')
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'description', 'logo')
        }),
        ('Контактная информация', {
            'fields': ('phone_number', 'email', 'address')
        }),
    )
    

