from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('contacts/', views.contact, name='contacts'),
    path('appointments/', views.appointments_view, name='appointments'),

    # ДОБАВЛЕНИЕ
    path('services/add/', views.service_create, name='service_create'),
    path('masters/add/', views.master_create, name='master_create'),
    path('clients/add/', views.client_create, name='client_create'),
    path('appointments/add/', views.appointment_create, name='appointment_create'),

    # УДАЛЕНИЕ
    path('services/delete/<int:pk>/', views.service_delete, name='service_delete'),
    path('masters/delete/<int:pk>/', views.master_delete, name='master_delete'),
    path('clients/delete/<int:pk>/', views.client_delete, name='client_delete'),
    path('appointments/delete/<int:pk>/', views.appointment_delete, name='appointment_delete'),

    # РЕДАКТИРОВАНИЕ
    path('appointments/edit/<int:pk>/', views.appointment_edit, name='appointment_edit'),
    path('services/edit/<int:pk>/', views.service_edit, name='service_edit'),
    path('masters/edit/<int:pk>/', views.master_edit, name='master_edit'),
    path('clients/edit/<int:pk>/', views.client_edit, name='client_edit'),

    # КЛИЕНТЫ
    path('clients/', views.client_list, name='client_list'),
]