from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Destination
from .forms import DestinationForm

def home(request):
    destinations = Destination.objects.all()
    return render(request, 'destinations/home.html', {'destinations': destinations})

def destination_list(request):
    destinations = Destination.objects.all()
    return render(request, 'destinations/list.html', {'destinations': destinations})

def destination_create(request):
    if request.method == 'POST':
        form = DestinationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Destination added successfuly!')
            return redirect('destination_list')
    else:
        form = DestinationForm()
    return render(request, 'destinations/form.html', {'form': form, 'action': 'Add'})

def destination_update(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    if request.method == 'POST':
        form = DestinationForm(request.POST, instance=destination)
        if form.is_valid():
            form.save()
            messages.success(request, 'Destination updated successfully!')
            return redirect('destination_list')
    else:
        form = DestinationForm(instance=destination)
    return render(request, 'destinations/form.html', {'form': form, 'action': 'Modify'})

def destination_delete(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    if request.method == 'POST':
        destination.delete()
        messages.success(request, 'Destination deleted successfully!')
        return redirect('destination_list')
    return render(request, 'destinations/confirm_delete.html', {'destination': destination})