from django.contrib import admin
from django.urls import path
from hello2 import views
from django.conf.urls import include, url
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    
    
    path('admin/', admin.site.urls),
    #path('',views.home,name='home'),
    path('', views.showform),
    #path('home',views.home,name='home'),
    path('showform', views.showform),
    path('about',views.about,name='about'),
    path('services',views.services,name='services'),
    path('team',views.team,name='team'),
    path('contact',views.contact,name='contact'),
   
    path('gallery',views.gallery,name='gallery'),
  #  path('saverecord',views.saverecord,name='saverocord'),
 
    
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)