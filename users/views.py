from django.contrib.auth.models import User
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.forms import SetPasswordForm
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.urls import reverse

def password_reset(request, uidb64=None, token=None):
    if request.method == 'GET' and uidb64 is None:
        return render(request, 'password_reset.html')

    if request.method == 'POST' and uidb64 is None:
        email = request.POST.get('email')
        user = User.objects.filter(email=email).first()

        if user:
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = default_token_generator.make_token(user)
            link = request.build_absolute_uri(
                reverse('password_reset', args=[uid, token])
            )

            send_mail('Password reset',f'Reset link: {link}',None,[email])

        return render(request, 'password_reset.html', {'sent': True})

    user = None
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except Exception:
        pass

    if user and default_token_generator.check_token(user, token):
        if request.method == 'POST':
            form = SetPasswordForm(user, request.POST)
            if form.is_valid():
                form.save()
                return render(request, 'password_reset.html', {'done': True})
        else:
            form = SetPasswordForm(user)

        return render(request, 'password_reset.html', {'form': form})

    return render(request, 'password_reset.html', {'invalid': True})

