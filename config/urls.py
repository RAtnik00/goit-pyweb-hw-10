from django.contrib import admin
from django.urls import path, include
from users.views import password_reset

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('quotes.urls')),
    path('password-reset/', password_reset, name='password_reset'),
    path('password-reset/<uidb64>/<token>/', password_reset, name='password_reset'),
]
