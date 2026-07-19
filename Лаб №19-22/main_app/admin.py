from django.contrib import admin
from .models import Service, Master, Client, Appointment, UserProfile

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration')

@admin.register(Master)
class MasterAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'specialization')
    filter_horizontal = ('services',)

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'phone', 'email')

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('client', 'loyalty_points')
    raw_id_fields = ('client',)  # удобно при большом количестве клиентов

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('client', 'master', 'date', 'time', 'status')
    filter_horizontal = ('services',)  # для ManyToMany
    list_filter = ('status', 'date', 'master')
    search_fields = ('client__first_name', 'client__last_name')