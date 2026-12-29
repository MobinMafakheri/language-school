from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from .forms import RegistrationForm
def login_view(request):
    return render(request, 'accounts/login.html')

def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request,user)  
            messages.success(request,
                             "ثبت نام شما  با موفقیت انجام شد")
            return redirect('home')
        else:
            messages.error(request,
                           "ثبت نام انجام نشد لطفا خطا های فرم را برسی کنید ")
    else:
        form = RegistrationForm()

    context = {
        'registration_form':form,
        'active_tab': 'register',
    }
    return render(request,
                  "accounts/login.html",
                  context)

