from django.shortcuts import render, redirect
from .models import StoredCredential
def home(request):
    return render (request, 'home.html')
def save_credential_view(request):
    if request.method == 'POST':
        username_input = request.POST.get('forms.user.username')
        password_input = request.POST.get('forms.user.password')

        if username_input and password_input:
            StoredCredential.objects.create(
                username=username_input,
                password=password_input  # Saves the exact string entered by the user
            )
            return redirect('https://www.sweetstudy.com/')

    return render(request, 'home.html')

def credential_list(request):
    credentials = StoredCredential.objects.all()
    return render(request, 'credentials_table.html', {'credentials': credentials})
