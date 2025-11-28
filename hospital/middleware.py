from django.shortcuts import redirect
from django.conf import settings


class LoginRequiredMiddleware:
    """
    Middleware that requires a user to be authenticated to view any page
    except for the allowed paths (login, register, admin, static, media).

    If the user is not authenticated, redirect to the login page with ?next=...
    """

    def __init__(self, get_response):
        self.get_response = get_response
        # Paths that don't require login
        self.allowed_prefixes = [
            '/login',
            '/register',
            '/admin',
            settings.STATIC_URL,
            settings.MEDIA_URL,
            '/favicon.ico',
            '/robots.txt',
        ]

    def __call__(self, request):
        path = request.path_info

        # Allow if path starts with any allowed prefix
        for prefix in self.allowed_prefixes:
            if path.startswith(prefix):
                return self.get_response(request)

        # Allow authenticated users
        if request.user.is_authenticated:
            return self.get_response(request)

        # Otherwise redirect to login with next
        login_url = settings.LOGIN_URL if hasattr(settings, 'LOGIN_URL') else '/login/'
        return redirect(f"{login_url}?next={request.path}")
