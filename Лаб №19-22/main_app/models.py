from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    duration = models.IntegerField(help_text="Длительность в минутах")
    image_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name


class Master(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    specialization = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    photo_url = models.URLField(blank=True, null=True)

    #  СВЯЗЬ ManyToMany с услугами
    services = models.ManyToManyField(
        Service,
        related_name='masters',
        blank=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Client(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class UserProfile(models.Model):
    client = models.OneToOneField(
        Client,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    birth_date = models.DateField(null=True, blank=True)
    address = models.CharField(max_length=200, blank=True)
    loyalty_points = models.IntegerField(default=0)

    def __str__(self):
        return f"Профиль {self.client.first_name}"


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Запланирована'),
        ('completed', 'Выполнена'),
        ('cancelled', 'Отменена'),
    ]

    #  СВЯЗЬ один ко многим 
    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    #  СВЯЗЬ ManyToMany с услугами 
    services = models.ManyToManyField(
        Service,
        related_name='appointments'
    )

    # СВЯЗЬ один ко многим
    master = models.ForeignKey(
        Master,
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    comment = models.TextField(blank=True)

    def __str__(self):
        # Вывод списка услуг для удобства
        services_str = ", ".join([s.name for s in self.services.all()])
        return f"{self.client} - {services_str} ({self.date} {self.time})"