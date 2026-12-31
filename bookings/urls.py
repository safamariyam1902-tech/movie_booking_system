from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    # HOME PAGE
    path("", views.home, name="home"),

    # LOGIN
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="login.html"
        ),
        name="login"
    ),

    path("register/", views.register, name="register"),

    # LOGOUT
    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),

    # MOVIE LIST
    path(
        "movies/",
        views.movie_list,
        name="movie_list"
    ),

    # MOVIE DETAILS
    path(
        "movies/<int:movie_id>/",
        views.movie_detail,
        name="movie_detail"
    ),

    # SHOW SELECTION
    path(
        "movies/<int:movie_id>/shows/",
        views.show_selection,
        name="show_selection"
    ),

    # SEAT SELECTION
    path(
        "shows/<int:show_id>/seats/",
        views.seat_selection,
        name="seat_selection"
    ),

    # BOOKING CONFIRMATION
    path(
        "booking/<str:reference>/",
        views.booking_confirmation,
        name="booking_confirmation"
    ),

    # ADMIN DASHBOARD
    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),

    # MANAGE BOOKINGS
    path(
        "manage-bookings/",
        views.manage_bookings,
        name="manage_bookings"
    ),

    # CANCEL BOOKING
    path(
        "manage-bookings/<int:booking_id>/cancel/",
        views.cancel_booking,
        name="cancel_booking"
    ),

]