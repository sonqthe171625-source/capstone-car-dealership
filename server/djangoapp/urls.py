from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path(route="djangoapp/login", view=views.login_user, name="djangoapp_login"),
    path(route="login", view=views.login_user, name="login"),
    path(route="djangoapp/logout", view=views.logout_request, name="djangoapp_logout"),
    path(route="logout", view=views.logout_request, name="logout"),
]
