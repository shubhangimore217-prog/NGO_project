from django.contrib import admin
from .models import ContactMessage, Volunteer ,Donation

# Register your models here.
admin.site.register(Volunteer)
admin.site.register(ContactMessage)
admin.site.register(Donation)