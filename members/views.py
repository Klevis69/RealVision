from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import House, Appointment
from .forms import HouseForm
from django.contrib.auth.decorators import login_required
from .models import ContactMessage
from django.views.decorators.csrf import csrf_protect
from .models import NewsletterSignup
from django.http import JsonResponse
from .forms import AppointmentForm

def index_view(request):
    houses = House.objects.all()
    return render(request, 'authenticate/index.html', {'houses': houses})

def about_view(request):
    return render(request, 'authenticate/about.html', {})

def property_view(request):
    houses = House.objects.all()
    return render(request, 'authenticate/property.html', {'houses': houses})

def contact_view(request):
    return render(request, 'authenticate/contact.html', {})

def appointment_view(request):
    return render(request, 'authenticate/appointment.html', {})

def login_user(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect('http://127.0.0.1:8000/admin/')
            else:
                return redirect('homepage')
        else: 
            messages.error(request, "There was an error logging in, try again...")
            return redirect('login')
    else:
        return render(request, 'authenticate/login.html', {})

@login_required
def homepage_view(request):
    houses = House.objects.filter(user=request.user)
    return render(request, 'authenticate/homepage.html', {'houses': houses})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def add_house(request):
    if request.method == 'POST':
        form = HouseForm(request.POST, request.FILES)
        if form.is_valid():
            house = form.save(commit=False)
            house.user = request.user  # Assign the logged-in user to the house
            house.save()
            return redirect('homepage')
    else:
        form = HouseForm()
    return render(request, 'authenticate/add_house.html', {'form': form})

def update_house(request, house_id):
    house = get_object_or_404(House, id=house_id)
    if request.method == "POST":
        form = HouseForm(request.POST, request.FILES, instance=house)
        if form.is_valid():
            form.save()
            return redirect('homepage')
    else:
        form = HouseForm(instance=house)
    return render(request, 'authenticate/update_house.html', {'form': form, 'house': house})

def delete_house(request, house_id):
    house = get_object_or_404(House, id=house_id)
    if request.method == "POST":
        house.delete()
        return redirect('homepage')
    return render(request, 'authenticate/delete_house.html', {'house': house})


def appointment(request, house_id):
    house = get_object_or_404(House, id=house_id)
    if request.method == 'POST':
        name = request.POST['name']
        phone = request.POST['phone']
        date = request.POST['date']
        time = request.POST['time']
        address = house.address
        city = house.city
        appointment = Appointment(name=name, phone=phone, date=date, time=time, address=address, city=city)
        appointment.save()
        return JsonResponse({'message': 'Appointment set successfully!'}, status=200)
    return render(request, 'authenticate/appointment.html', {'house': house})



@csrf_protect
def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        contact_message = ContactMessage(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )
        contact_message.save()

        return JsonResponse({'message': 'Message sent successfully!'}, status=200)
    return render(request, 'authenticate/contact.html')


@csrf_protect
def newsletter_signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        # Check if the email already exists
        if NewsletterSignup.objects.filter(email=email).exists():
            return JsonResponse({'message': 'Email already subscribed.'}, status=400)
        else:
            # If email does not exist, create a new entry
            newsletter_signup = NewsletterSignup(email=email)
            newsletter_signup.save()
            return JsonResponse({'message': 'Subscription successful!'}, status=200)
    return redirect('index')


