from django.contrib import admin
from django.urls import path
christina/html-css-updates
from accounts import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("intake/", views.intake, name="intake"),
]



urlpatterns = [
    path("admin/", admin.site.urls),
]
 main
