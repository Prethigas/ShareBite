from django.contrib import admin
from django.urls import include, path
from food import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("food.urls")),
    path('', views.home, name='home')
]
