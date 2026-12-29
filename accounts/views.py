from django.shortcuts import render, redirect
from django.contrib.auth import login,logout
from django.contrib import messages
from .forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

@login_required
def account_view(request):
    user = request.user

    context = {
        'user':user
    }

    return render(
        request,'accounts/account.html',context
    )


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request,
                                  data = request.POST
                                  )
        if form.is_valid():
            user = form.get_user()

            login(request,user)

            if request.POST.get('remember_me'):
                request.session.set_expiry(60*60*24*14)
            else:
                request.session.set_expiry(0)
            messages.success(
                request,
                "با موفقیت وارد حساب کاربری خود شدید "
            )
            return redirect('account')
        else:
            messages.error(request,
                           "ورود انجام نشد فیلد ها را به درستی وارد کنید  ")
    else:
        form = AuthenticationForm(request)

    context =  {
        "login_form":form,
        "active_tab": 'login',
    }
    return render(request,
                    'accounts/login.html',
                    context)



def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request,user)  
            messages.success(request,
                             "ثبت نام شما  با موفقیت انجام شد")
            return redirect('account')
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

def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(
            request,
            'با موفقیت از حساب خود خارج شدید'
        )
        return redirect('home')
    
    return redirect('home')
