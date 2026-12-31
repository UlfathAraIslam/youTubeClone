
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.views import View

from .forms import LoginForm


class LoginView(View):

    def get(self, request):
        form = LoginForm()

        context = {
            'form': form,
            'next': request.GET.get('next','')
        }

        return render(request, 'login.html', context)

    def post(self, request):
        form = LoginForm(request.POST)

        if form.is_valid():

            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)

                next_url = request.POST.get('next')

                if next_url:
                    return redirect(next_url)

                return redirect('home')

            messages.error(request, 'Invalid username or password.')

        context = {
            'form': form,
            'next': request.POST.get('next','')
        }

        return render(request, 'login.html', context)
