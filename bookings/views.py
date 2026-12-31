
from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction, IntegrityError
from django.db.models import Sum, Count
from django.contrib.auth.decorators import login_required
from django.db import models
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from .forms import BookingCustomerForm, UserRegistrationForm
from .models import UserProfile
from django.contrib import messages
from django.db.models import Q
from datetime import datetime
from decimal import Decimal, InvalidOperation
from .models import Movie, Theatre, Show, Seat, Booking, BookedSeat
from .forms import BookingCustomerForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


# HOME PAGE

def home(request):

    movies = Movie.objects.filter(
        is_available=True
    ).order_by("-id")[:6]

    return render(request, "home.html", {
        "movies": movies
    })


# MOVIE LIST

def movie_list(request):
    languages = Movie.objects.values_list(
        'language', flat=True
    ).distinct()

    selected_language = request.GET.get('language', '')

    movies = Movie.objects.filter(is_available=True)

    if selected_language:
        movies = movies.filter(language=selected_language)

    context = {
        'movies': movies,
        'languages': languages,
        'selected_language': selected_language,
    }

    return render(request, 'movie_list.html', context)


# MOVIE DETAILS

def movie_detail(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    shows = Show.objects.filter(
        movie=movie
    ).select_related("theatre").order_by("show_date", "show_time")

    search = request.GET.get("search", "").strip()

    if search:

        shows = shows.filter(
            Q(theatre__theatre_name__icontains=search) |
            Q(theatre__location__icontains=search)
        )

        try:
            price = Decimal(search)
            shows = shows | Show.objects.filter(
                movie=movie,
                ticket_price=price
            )
        except InvalidOperation:
            pass

        try:
            show_time = datetime.strptime(search, "%H:%M").time()
            shows = shows | Show.objects.filter(
                movie=movie,
                show_time=show_time
            )
        except ValueError:
            pass

        try:
            show_date = datetime.strptime(search, "%Y-%m-%d").date()
            shows = shows | Show.objects.filter(
                movie=movie,
                show_date=show_date
            )
        except ValueError:
            pass

        days = {
            "monday": 2,
            "tuesday": 3,
            "wednesday": 4,
            "thursday": 5,
            "friday": 6,
            "saturday": 7,
            "sunday": 1,
        }

        day_number = days.get(search.lower())

        if day_number:
            shows = shows | Show.objects.filter(
                movie=movie,
                show_date__week_day=day_number
            )

        shows = shows.distinct().order_by("show_date", "show_time")

    return render(request, "movie_detail.html", {
        "movie": movie,
        "shows": shows,
    })


# SHOW SELECTION

def show_selection(request, movie_id):

    movie = get_object_or_404(
        Movie,
        id=movie_id
    )

    shows = Show.objects.filter(
        movie=movie
    ).select_related("theatre").order_by(
        "show_date",
        "show_time"
    )

    if request.method == "POST":

        show_id = request.POST.get("show_id")

        if show_id:

            show = get_object_or_404(
                Show,
                id=show_id,
                movie=movie
            )

            return redirect(
                "seat_selection",
                show_id=show.id
            )

    return render(request, "show_selection.html", {
        "movie": movie,
        "shows": shows
    })


# SEAT SELECTION AND BOOKING

def seat_selection(request, show_id):

    show = get_object_or_404(Show, id=show_id)

    seats = Seat.objects.filter(
        theatre=show.theatre
    ).order_by("seat_number")

    booked_ids = list(
        BookedSeat.objects.filter(
            show=show,
            booking__status="Confirmed"
        ).values_list("seat_id", flat=True)
    )

    form = BookingCustomerForm()
    error = None
    selected_count = 0
    total_amount = 0

    if request.method == "POST":

        # Prevent booking if the user is not logged in
        if not request.user.is_authenticated:
            return redirect("login")

        form = BookingCustomerForm(request.POST)

        selected_ids = request.POST.getlist("seats")

        selected_seats = seats.filter(id__in=selected_ids)

        selected_count = selected_seats.count()

        total_amount = show.ticket_price * selected_count

        if not selected_count:

            error = "Please select at least one seat."

        elif not form.is_valid():

            error = "Please enter valid customer details."

        elif len(selected_ids) != selected_count:

            error = "Invalid seat selection."

        else:

            try:

                with transaction.atomic():

                    if BookedSeat.objects.filter(
                        show=show,
                        seat__in=selected_seats,
                        booking__status="Confirmed"
                    ).exists():

                        raise ValueError("Some seats are already booked.")

                    booking = form.save(commit=False)

                    booking.show = show
                    booking.total_amount = total_amount
                    booking.status = "Confirmed"

                    booking.save()

                    for seat in selected_seats:

                        BookedSeat.objects.create(
                            booking=booking,
                            show=show,
                            seat=seat
                        )

            except (IntegrityError, ValueError):

                error = "Some selected seats are unavailable. Please select again."

                booked_ids = list(
                    BookedSeat.objects.filter(
                        show=show,
                        booking__status="Confirmed"
                    ).values_list("seat_id", flat=True)
                )

            else:

                return redirect(
                    "booking_confirmation",
                    reference=booking.booking_reference
                )

    # Recommend movies from the same genre


    selected_genres = [
        genre.strip()
        for genre in show.movie.genre.split(",")
        if genre.strip()
    ]
    recommended_movies = Movie.objects.filter(
        is_available=True
    ).exclude(
        id=show.movie.id
    )

    recommended_movies = [
        movie for movie in recommended_movies
        if any(
            genre.strip() in selected_genres
            for genre in movie.genre.split(",")
        )
    ][:4]
    return render(request, "seat_selection.html", {
        "show": show,
        "seats": seats,
        "booked_ids": booked_ids,
        "form": form,
        "ticket_price": show.ticket_price,
        "selected_count": selected_count,
        "total_amount": total_amount,
        "error": error,
        "recommended_movies": recommended_movies,
    })


# BOOKING CONFIRMATION

def booking_confirmation(request, reference):

    booking = get_object_or_404(
        Booking,
        booking_reference=reference
    )

    booked_seats = BookedSeat.objects.filter(
        booking=booking
    ).select_related("seat")

    return render(request, "booking_confirmation.html", {
        "booking": booking,
        "booked_seats": booked_seats,
    })


# ADMIN DASHBOARD

def dashboard(request):

    total_movies = Movie.objects.count()

    total_theatres = Theatre.objects.count()

    total_shows = Show.objects.count()

    total_bookings = Booking.objects.filter(
        status="Confirmed"
    ).count()

    total_revenue = Booking.objects.filter(
        status="Confirmed"
    ).aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    recent_bookings = Booking.objects.select_related(
        "show",
        "show__movie",
        "show__theatre"
    ).order_by("-booking_date")[:5]

    return render(
        request,
        "dashboard.html",
        {
            "total_movies": total_movies,
            "total_theatres": total_theatres,
            "total_shows": total_shows,
            "total_bookings": total_bookings,
            "total_revenue": total_revenue,
            "recent_bookings": recent_bookings
        }
    )


# MANAGE BOOKINGS

def manage_bookings(request):

    bookings = Booking.objects.select_related(
        "show",
        "show__movie",
        "show__theatre"
    ).order_by("-booking_date")

    return render(
        request,
        "manage_bookings.html",
        {
            "bookings": bookings
        }
    )


# CANCEL BOOKING


def cancel_booking(request, booking_id):

    booking = get_object_or_404(
        Booking,
        id=booking_id
    )

    if request.method == "POST":

        booking.status = "Cancelled"
        booking.save()

        messages.success(
            request,
            "Booking cancelled successfully!"
        )

    return redirect("manage_bookings")



# USER REGISTRATION
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")

    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})