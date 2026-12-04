from django.shortcuts import render
from .forms import ContactForm


def home(request):
    return render(request, 'index.html')


def intake(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            return render(request, 'confirmation.html')

    else:
        form = ContactForm()

    return render(request, 'intake_form.html', {'form': form})