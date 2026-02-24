from django.contrib import admin

# Register your models here.
from .models import Event, Student, Registration

admin.site.register(Event)
admin.site.register(Student)
admin.site.register(Registration)
