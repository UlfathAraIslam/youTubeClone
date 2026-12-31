
from django.shortcuts import redirect
from django.urls import reverse


class AuthenticationMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        login_url = reverse('login')

        # Allow access to the login page
        if request.path == login_url:
            return self.get_response(request)

        # Allow authenticated users
        if request.user.is_authenticated:
            return self.get_response(request)

        # Redirect unauthenticated users to login
        return redirect(f'{login_url}?next={request.get_full_path()}')
