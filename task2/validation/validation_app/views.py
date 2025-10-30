from django.shortcuts import render
from django.http import HttpResponse
from . forms import PeselForm

# Create your views here.
def index(request):
    if request.method=="POST":
        form=PeselForm(request.POST)

        if form.is_valid():
            form.save()
            return HttpResponse('succes')
    else:
        form=PeselForm

    return render(request,'validation_app/validation.html',{'form':form})