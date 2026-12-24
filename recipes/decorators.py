from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect


def role_required(role):
    def decorator(view):
        @login_required
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            if request.user.role != role:
                messages.error(request, 'You do not have permission to access that page.')
                return redirect('recipes:home')
            return view(request, *args, **kwargs)
        return wrapped
    return decorator
