from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Booking, UserProfile


class BookingCustomerForm(forms.ModelForm):

    class Meta:
        model = Booking
        fields = ["customer_name", "email"]

        widgets = {
            "customer_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your full name"
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your email"
            })
        }


class UserRegistrationForm(UserCreationForm):

    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your full name"
        })
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your email"
        })
    )

    phone = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your phone number"
        })
    )

    class Meta:
        model = User
        fields = [
            "first_name",
            "email",
            "phone",
            "password1",
            "password2"
        ]

    def clean_email(self):
        email = self.cleaned_data["email"]

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Email already registered.")

        return email

    def clean_phone(self):
        phone = self.cleaned_data["phone"]

        if UserProfile.objects.filter(phone=phone).exists():
            raise forms.ValidationError("Phone number already registered.")

        return phone

    def save(self, commit=True):
        user = super().save(commit=False)

        phone = self.cleaned_data["phone"]

        # Use phone as the Django username.
        user.username = phone
        user.first_name = self.cleaned_data["first_name"]
        user.email = self.cleaned_data["email"]

        if commit:
            user.save()

            UserProfile.objects.create(
                user=user,
                phone=phone
            )

        return user