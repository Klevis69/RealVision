from django import forms
from .models import House
from .models import ContactMessage
from .models import Appointment

class HouseForm(forms.ModelForm):
    class Meta:
        model = House
        fields = ['market', 'type', 'price', 'address', 'city', 'size', 'bedrooms', 'bathrooms', 'photos'] 


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']

    

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['name', 'phone', 'date', 'time']
        widgets = {
            'address': forms.HiddenInput(),
            'city': forms.HiddenInput(),
        }