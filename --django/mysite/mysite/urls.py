"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
# from core import views   # ✅ THIS WAS MISSING
from core.views import home, about, contact, clints  # ✅ THIS WAS MISSING

urlpatterns = [
    path('admin/', admin.site.urls),
#      path('/core/views.py', views.home, name='home'),
    # path('', views.home, name='home'),  # ✅ FIXED
    path('', home,name='home'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('clints/', clints, name='clints'),
 ]
