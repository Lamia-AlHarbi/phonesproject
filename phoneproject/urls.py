"""
URL configuration for phoneproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from mobile import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("",views.Landpage,name='Landpage'),
    path('admin/', admin.site.urls), # Route>Url
    path('link1/',views.Link1),
    path('getdata/',views.GetData),
    path('data/<str:name>/',views.data),
    path('add/<int:p1>/<int:p2>/<int:p3>',views.add),
    path('exam/<str:p1>/<str:p2>/<str:p3>',views.exam),
    path('runindex/',views.runindex),
    path('aboutus/',views.aboutus,name='aboutus'),
    path('bogs/',views.blog,name='blog'),
    path('getphonemenue/',views.getphonemenue,name='getphonemenue'),
    path('invoise/',views.inviose,name="inviose"),
    path('Details/',views.Details,name="Details"),
    path('add_cart/',views.add_cart, name="add_cart"),
    path('checkout/',views.checkout, name="Checkout"),
    path('auth_login/',views.auth_login, name="auth_login"),
    path('auth_register/',views.auth_register, name='auth_register'),
    path("auth_logout/", views.auth_logout, name="auth_logout"),
    path('cartproduct/',views.cartproduct,name="cartproduct"),
    path('get_remote/',views.get_remote_products),
    
    
    
 ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

