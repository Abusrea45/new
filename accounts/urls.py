from django.urls import path

from .views import UserLoginView, logout_view, signup

app_name = 'accounts'

urlpatterns = [
    path('signup/', signup, name='signup'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', logout_view, name='logout'),
]
