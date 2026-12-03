from django.contrib import admin
from .models import *
from .models import ContactMessage
from .models import NewsletterSignup
from .models import Appointment

admin.site.register(House)
admin.site.register(ContactMessage)
admin.site.register(NewsletterSignup)
admin.site.register(Appointment)