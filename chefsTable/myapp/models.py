from django.db import models

# Create your models here.


class MenuCategory(models.Model):
    menu_category_name = models.CharField(max_length = 100)

class Menu(models.Model):
    menu_item = models.CharField(max_length = 100)
    price = models.IntegerField()
    year = models.IntegerField()
    category_id = models.ForeignKey(MenuCategory, on_delete=models.PROTECT, default=None)

class Customer(models.Model):
    name = models.CharField(max_length = 100)
    reservation = models.CharField(max_length = 100)
    seats = models.IntegerField()

    def __str__(self):
        return self.name

class Logger(models.Model):
    first_name = models.CharField(max_length = 200)
    last_name = models.CharField(max_length = 200)
    time_log = models.TimeField()

class Reservation(models.Model):
    name = models.CharField(max_length = 200)
    contact = models.CharField('Phone number', max_length = 200)
    time = models.TimeField()
    count = models.IntegerField()
    notes = models.CharField(max_length = 300, blank=True)

    def __str__(self):
        return self.name
