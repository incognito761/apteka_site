from django.urls import path
from . import views

app_name = "catalog"

urlpatterns = [
    path("", views.index, name="index"),
    path("search/", views.search, name="search"),
    path("medicine/<int:pk>/", views.medicine_detail, name="medicine_detail"),
    path("pharmacy/<int:pk>/", views.pharmacy_detail, name="pharmacy_detail"),

    path("order/<int:order_id>/", views.order_detail, name="order_detail"),
    path("order/<int:order_id>/success/", views.order_success, name="order_success"),
    path("my-orders/", views.my_orders, name="my_orders"),

    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]
