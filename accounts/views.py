from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.views import View

# Create your views here.
class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')
    def post(self, request : {POST}):
        username = request.POST.get('username')
        password = request.POST.get('password')

        print(f"authentication started, username: {username}, password: {password}")

        user = authenticate(request, username=username, password=password)

        print(f"authentication result: {user}")

        if user is not None:
            login(request, user)
            print(f"user logged in")
            return redirect('home_page')

        print(f"user not logged in, invalid credentials")

        messages.error(request,'Invalid username or password.')

        return render(request, 'login.html')