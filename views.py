
from django.shortcuts import render
from .models import Donor ,EmergencyRequest
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required 

def register(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        if not age.isdigit() or int(age) < 18 or int(age) > 65:
         return render(request, "donors/register.html", {
          "error": "Age must be between 18 and 65."
    })
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        blood_group = request.POST.get("blood_group")
        city = request.POST.get("city")
        pincode = request.POST.get("pincode", "")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        is_available = request.POST.get("is_available") == "on"

        if password != confirm_password:
            return render(request, "donors/register.html", {
                "error": "Passwords do not match!"
            })

        if Donor.objects.filter(email=email).exists() or User.objects.filter(username=email).exists():
            return render(request, "donors/register.html", {
                "error": "This email is already registered!"
            })

        User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        Donor.objects.create(
            name=name,
            age=age,
            email=email,
            phone=phone,
            blood_group=blood_group,
            city=city,
            pincode=pincode,
            is_available=is_available
        )

        return render(request, "donors/register.html", {
            "success": True
        })

    return render(request, "donors/register.html")

# Create your views here.
def search_donors(request):
    donors = Donor.objects.filter(is_available=True)

    blood_group = request.GET.get("blood_group")
    city = request.GET.get("city")
    pincode = request.GET.get("pincode")

    if blood_group:
        donors = donors.filter(blood_group=blood_group)

    if city:
        donors = donors.filter(city__iexact=city)

    if pincode:
        donors = donors.filter(pincode=pincode)

    return render(request, "donors/search.html", {
        "donors": donors
    })
    
def home(request):
    return render(request, "donors/home.html")
def donor_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("home")

        return render(request, "donors/login.html", {
            "error": "Invalid email or password"
        })

    return render(request, "donors/login.html")

def donor_logout(request):
    logout(request)
    return redirect("home")
@login_required
def donor_profile(request):
    donor = Donor.objects.get(email=request.user.email)

    return render(request, "donors/profile.html", {
        "donor": donor
    })
@login_required
def edit_profile(request):
    donor = Donor.objects.get(email=request.user.email)

    if request.method == "POST":
        donor.name = request.POST.get("name")
        donor.age = request.POST.get("age")
        donor.phone = request.POST.get("phone")
        donor.city = request.POST.get("city")

        donor.save()

        return redirect("profile")

    return render(request, "donors/edit_profile.html", {
        "donor": donor
    })

@login_required
def update_availability(request):
    donor = Donor.objects.get(email=request.user.email)

    if request.method == "POST":
        donor.is_available = not donor.is_available
        donor.save()

    return redirect("profile")
def emergency_request(request):
    if request.method == "POST":
        name = request.POST.get("name")
        blood_group = request.POST.get("blood_group")
        city = request.POST.get("city")
        pincode = request.POST.get("pincode")
        units = request.POST.get("units")
        contact_phone = request.POST.get("contact_phone")

        EmergencyRequest.objects.create(
            name=name,
            blood_group=blood_group,
            city=city,
            pincode=pincode,
            units=units,
            contact_phone=contact_phone
        )

        matching_donors = Donor.objects.filter(
        blood_group=blood_group,
        city__iexact=city,
        is_available=True
)

        return render(request, "donors/emergency_results.html", {
             "matching_donors": matching_donors,
             "blood_group": blood_group,
             "city": city,
})

    return render(request, "donors/emergency_request.html")  