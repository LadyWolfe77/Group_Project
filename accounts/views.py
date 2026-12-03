from django.shortcuts import render
from .forms import ContactForm


def home(request):
    return render(request, 'index.html')


def intake(request):
    form = ContactForm()

    return render(request, 'intake_form.html', {'form': form})