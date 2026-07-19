from django import forms
from .models import Service, Master, Client, Appointment

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name', 'description', 'price', 'duration', 'image_url']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

class MasterForm(forms.ModelForm):
    class Meta:
        model = Master
        fields = ['first_name', 'last_name', 'specialization', 'description', 'photo_url', 'services']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'services': forms.SelectMultiple(attrs={'size': 5}),
        }

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['first_name', 'last_name', 'phone', 'email']

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['client', 'services', 'master', 'date', 'time', 'status', 'comment']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'comment': forms.Textarea(attrs={'rows': 2}),
            'services': forms.SelectMultiple(attrs={'size': 4}),
        }