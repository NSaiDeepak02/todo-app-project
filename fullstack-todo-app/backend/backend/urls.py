from django.contrib import admin
from django.urls import path, include
from todoapp.views import home

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home page (test endpoint)
    path('', home, name='home'),

    # Todo + Auth APIs
    path('api/', include('todoapp.urls')),
]




