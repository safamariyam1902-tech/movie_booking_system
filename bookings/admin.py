from django.contrib import admin
from .models import Movie, Theatre, Show, Seat, Booking, BookedSeat


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = (
        "movie_name",
        "language",
        "genre",
        "rating",
        "duration",
        "release_date",
        "is_available",
    )

    list_filter = (
        "genre",
        "language",
        "rating",
        "is_available",
    )

    search_fields = (
        "movie_name",
        "genre",
        "language",
    )


@admin.register(Theatre)
class TheatreAdmin(admin.ModelAdmin):
    list_display = ("theatre_name", "location", "total_seats")


@admin.register(Show)
class ShowAdmin(admin.ModelAdmin):
    list_display = (
        "movie",
        "theatre",
        "show_date",
        "show_time",
        "ticket_price",
    )


@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ("seat_number", "theatre")


class BookedSeatInline(admin.TabularInline):
    model = BookedSeat
    extra = 0


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "booking_reference",
        "customer_name",
        "email",
        "show",
        "total_amount",
        "status",
    )

    search_fields = (
        "booking_reference",
        "customer_name",
        "email",
    )

    list_filter = ("status",)
    inlines = [BookedSeatInline]


@admin.register(BookedSeat)
class BookedSeatAdmin(admin.ModelAdmin):
    list_display = ("booking", "show", "seat")