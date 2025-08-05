from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Department)
admin.site.register(School)
admin.site.register(UserType)
admin.site.register(Profile)