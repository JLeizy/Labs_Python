from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Service, Master, Client, Appointment
from .forms import ServiceForm, MasterForm, ClientForm, AppointmentForm

# ===== СУЩЕСТВУЮЩИЕ ФУНКЦИИ (оставьте как есть) =====
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    services = Service.objects.all().prefetch_related('masters')
    masters = Master.objects.all().prefetch_related('services')
    return render(request, 'services.html', {'services': services, 'masters': masters})

def contact(request):
    return render(request, 'contact.html')

def appointments_view(request):
    appointments = Appointment.objects.all().select_related('client', 'master').prefetch_related('services')
    total = appointments.count()
    scheduled = appointments.filter(status='scheduled').count()
    completed = appointments.filter(status='completed').count()
    cancelled = appointments.filter(status='cancelled').count()
    context = {
        'appointments': appointments,
        'total': total,
        'scheduled': scheduled,
        'completed': completed,
        'cancelled': cancelled,
    }
    return render(request, 'appointments.html', context)

# ===== НОВЫЕ ФУНКЦИИ ДЛЯ ДОБАВЛЕНИЯ/УДАЛЕНИЯ =====

# ----- УСЛУГИ -----
def service_create(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Услуга добавлена!')
            return redirect('services')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = ServiceForm()
    return render(request, 'service_form.html', {'form': form, 'title': 'Добавить услугу'})

def service_delete(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == 'POST':
        service.delete()
        messages.success(request, 'Услуга удалена!')
        return redirect('services')
    return render(request, 'confirm_delete.html', {'object': service, 'type': 'услугу'})

# ----- МАСТЕРА -----
def master_create(request):
    if request.method == 'POST':
        form = MasterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Мастер добавлен!')
            return redirect('services')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = MasterForm()
    return render(request, 'master_form.html', {'form': form, 'title': 'Добавить мастера'})

def master_delete(request, pk):
    master = get_object_or_404(Master, pk=pk)
    if request.method == 'POST':
        master.delete()
        messages.success(request, 'Мастер удалён!')
        return redirect('services')
    return render(request, 'confirm_delete.html', {'object': master, 'type': 'мастера'})

# ----- КЛИЕНТЫ -----
def client_list(request):
    clients = Client.objects.all()
    return render(request, 'client_list.html', {'clients': clients})

def client_create(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Клиент добавлен!')
            return redirect('client_list')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = ClientForm()
    return render(request, 'client_form.html', {'form': form, 'title': 'Добавить клиента'})

def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        client.delete()
        messages.success(request, 'Клиент удалён!')
        return redirect('client_list')
    return render(request, 'confirm_delete.html', {'object': client, 'type': 'клиента'})

# ----- ЗАПИСИ -----
def appointment_create(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись создана!')
            return redirect('appointments')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = AppointmentForm()
    return render(request, 'appointment_form.html', {'form': form, 'title': 'Создать запись'})

def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        appointment.delete()
        messages.success(request, 'Запись удалена!')
        return redirect('appointments')
    return render(request, 'confirm_delete.html', {'object': appointment, 'type': 'запись'})

# ===== РЕДАКТИРОВАНИЕ =====

def service_edit(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == 'POST':
        form = ServiceForm(request.POST, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, 'Услуга обновлена!')
            return redirect('services')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки.')
    else:
        form = ServiceForm(instance=service)
    return render(request, 'service_form.html', {'form': form, 'title': 'Редактировать услугу'})

def master_edit(request, pk):
    master = get_object_or_404(Master, pk=pk)
    if request.method == 'POST':
        form = MasterForm(request.POST, instance=master)
        if form.is_valid():
            form.save()
            messages.success(request, 'Мастер обновлён!')
            return redirect('services')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки.')
    else:
        form = MasterForm(instance=master)
    return render(request, 'master_form.html', {'form': form, 'title': 'Редактировать мастера'})

def client_edit(request, pk):
    client = get_object_or_404(Client, pk=pk)
    if request.method == 'POST':
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            messages.success(request, 'Клиент обновлён!')
            return redirect('client_list')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки.')
    else:
        form = ClientForm(instance=client)
    return render(request, 'client_form.html', {'form': form, 'title': 'Редактировать клиента'})

def appointment_edit(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Запись обновлена!')
            return redirect('appointments')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки.')
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, 'appointment_form.html', {'form': form, 'title': 'Редактировать запись'})