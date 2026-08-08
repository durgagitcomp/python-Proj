from .forms import home
from django.shortcuts import render, redirect
from django.http import HttpResponse


def showform(request):
    form= home(request.POST or None)
    if form.is_valid():
        form.save()
  
    context= {'form': form }
        
    return render(request, 'home.html', context)

def about(request):
    return render(request,'about.html')
def services(request):
    return render(request,'services.html')    
def team(request):
    return render(request,'team.html') 
def contact(request):
    return render(request,'contact.html')
def gallery(request):
    return render(request,'gallery.html')

#def home(request):
    #return HttpResponse("<h6> welcome to Madam Nitika and Parul <br> Durga Computer Coachin Institute </h6>")   
    #return render(request,'home.html')