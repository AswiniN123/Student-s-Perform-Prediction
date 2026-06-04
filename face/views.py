import numpy as np

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from face.ml_model import load_model

model = load_model()
# Create your views here.
@login_required
def indexView(request):
    return render(request, "face/index.html")

def loginView(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        next_url = request.POST.get("next") or "home"
        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect(next_url)

        messages.error(request, "Invalid email or password.")

    return render(request, "face/login.html", {"next": request.GET.get("next", "")})

def registerView(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")
        UserModel = get_user_model()

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
        elif UserModel.objects.filter(email__iexact=email).exists():
            messages.error(request, "An account with this email already exists.")
        else:
            username = email[:150]
            user = UserModel.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            return redirect("home")

    return render(request, "face/register.html")

def logoutView(request):
    logout(request)
    return redirect("login")

@login_required
def predictionView(request):
    if request.method == "POST":
        gender = request.POST["gender"]
        age = request.POST["age"]
        location = request.POST["location"]
        famsize = request.POST["famsize"]
        traveltime = request.POST["traveltime"]
        studytime = request.POST["studytime"]
        failures = request.POST["failures"]
        paid = request.POST["paid"]
        activities = request.POST["activities"]
        nursery = request.POST["nursery"]
        higher = request.POST["higher"]
        internet = request.POST["internet"]
        freetime = request.POST["freetime"]
        health = request.POST["health"]

        
        data = np.array([ gender, age, location, famsize, traveltime, studytime, failures,
                            paid, activities, nursery, higher, internet,freetime, health], dtype=float).reshape(-1,14)
        result = round(model.predict(data)[0])
        context = {"result" : result}
        return render(request, "face/result.html", context)
    return render(request, "face/prediction.html")
