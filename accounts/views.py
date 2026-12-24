from django.contrib.auth import logout
from django.contrib.auth.views import LoginView
from django.contrib.messages import success
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST

from .forms import LoginForm, SignUpForm


def signup(request):
    if request.user.is_authenticated:
        return redirect('recipes:home')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            success(request, 'Account created successfully. You can now log in.')
            return redirect('accounts:login')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})


class UserLoginView(LoginView):
    form_class = LoginForm
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        if self.request.user.role == 'admin':
            return reverse_lazy('recipes:manage')
        return reverse_lazy('recipes:browse')


@require_POST
def logout_view(request):
    logout(request)
    return redirect('accounts:login')
