import uuid

from django.db import models
from django.conf import settings


class Movie(models.Model):
    movie_name = models.CharField(max_length=150)
    description = models.TextField()
    language = models.CharField(max_length=50)
    duration = models.PositiveIntegerField()
    poster = models.ImageField(
        upload_to="movie_posters/",
        blank=True,
        null=True
    )
    release_date = models.DateField()
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    genre = models.CharField(max_length=100, default="Other")
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.movie_name


class Theatre(models.Model):
    theatre_name = models.CharField(max_length=150)
    location = models.CharField(max_length=200)
    total_seats = models.PositiveIntegerField(default=30)

    def __str__(self):
        return self.theatre_name


class Show(models.Model):
    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name="shows"
    )
    theatre = models.ForeignKey(
        Theatre,
        on_delete=models.CASCADE
    )
    show_date = models.DateField()
    show_time = models.TimeField()
    ticket_price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.movie} - {self.theatre}"


class Seat(models.Model):
    theatre = models.ForeignKey(
        Theatre,
        on_delete=models.CASCADE,
        related_name="seats"
    )
    seat_number = models.CharField(max_length=10)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["theatre", "seat_number"],
                name="unique_seat_per_theatre"
            )
        ]

    def __str__(self):
        return self.seat_number


class Booking(models.Model):

    STATUS_CHOICES = [
        ("Confirmed", "Confirmed"),
        ("Cancelled", "Cancelled"),
    ]

    booking_reference = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        editable=False
    )

    customer_name = models.CharField(max_length=120)
    email = models.EmailField()

    show = models.ForeignKey(
        Show,
        on_delete=models.PROTECT
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    booking_date = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Confirmed"
    )

    def save(self, *args, **kwargs):
        if not self.booking_reference:
            code = uuid.uuid4().hex[:8].upper()
            self.booking_reference = f"BK-{code}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.booking_reference


class BookedSeat(models.Model):

    booking = models.ForeignKey(
        Booking,
        on_delete=models.CASCADE,
        related_name="booked_seats"
    )

    show = models.ForeignKey(
        Show,
        on_delete=models.CASCADE
    )

    seat = models.ForeignKey(
        Seat,
        on_delete=models.PROTECT
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["show", "seat"],
                name="unique_seat_for_each_show"
            )
        ]

    def __str__(self):
        return f"{self.show} - {self.seat}"


class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    phone = models.CharField(max_length=15, unique=True)

    def __str__(self):
        return self.user.username