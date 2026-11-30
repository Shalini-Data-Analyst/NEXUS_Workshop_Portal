
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from PIL import Image
from io import BytesIO

from .models import Profile


# ============================================================
# SHARED PROFILE IMAGE VALIDATION
# ============================================================

def validate_profile_photo(photo):
    if not photo:
        return photo

    # Maximum file size: 2 MB
    if photo.size > 2 * 1024 * 1024:
        raise ValidationError("Image must be 2 MB or smaller.")

    # Allowed file extensions
    allowed_extensions = ["jpg", "jpeg", "png", "webp"]
    extension = photo.name.rsplit(".", 1)[-1].lower()

    if extension not in allowed_extensions:
        raise ValidationError("Choose a JPG, PNG or WEBP image.")

    # Verify that the uploaded file is actually an image
    try:
        image = Image.open(photo)
        image.verify()
    except Exception:
        raise ValidationError("The uploaded file is not a valid image.")

    # Reset file pointer after verification
    photo.seek(0)

    return photo


# ============================================================
# SIGNUP FORM
# ============================================================

class SignupForm(UserCreationForm):

    first_name = forms.CharField(
        required=True,
        min_length=2,
        max_length=50,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter your first name",
            "autocomplete": "given-name",
        })
    )

    last_name = forms.CharField(
        required=True,
        min_length=2,
        max_length=50,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter your last name",
            "autocomplete": "family-name",
        })
    )

    username = forms.CharField(
        required=True,
        min_length=4,
        max_length=150,
        widget=forms.TextInput(attrs={
            "placeholder": "Choose a username",
            "autocomplete": "username",
        })
    )

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            "placeholder": "Enter your email address",
            "autocomplete": "email",
        })
    )

    photo = forms.ImageField(
        required=False,
        help_text="JPG, PNG or WEBP. Maximum 2 MB."
    )

    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "autocomplete": "new-password",
            "placeholder": "Create a strong password",
        })
    )

    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "autocomplete": "new-password",
            "placeholder": "Confirm your password",
        })
    )

    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "username",
            "email",
            "password1",
            "password2",
        ]

    # Validate email and prevent duplicate accounts
    def clean_email(self):
        email = self.cleaned_data.get("email", "").strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError(
                "An account already uses this email address."
            )

        return email

    # Validate username
    def clean_username(self):
        username = self.cleaned_data.get("username", "").strip()

        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError(
                "This username is already taken."
            )

        if not username.replace("_", "").isalnum():
            raise ValidationError(
                "Username can contain letters, numbers and underscores only."
            )

        return username

    # Validate first name
    def clean_first_name(self):
        name = self.cleaned_data.get("first_name", "").strip()

        if not name.replace(" ", "").isalpha():
            raise ValidationError(
                "First name must contain letters only."
            )

        return name

    # Validate last name
    def clean_last_name(self):
        name = self.cleaned_data.get("last_name", "").strip()

        if not name.replace(" ", "").isalpha():
            raise ValidationError(
                "Last name must contain letters only."
            )

        return name

    # Validate uploaded photo
    def clean_photo(self):
        photo = self.cleaned_data.get("photo")
        return validate_profile_photo(photo)

    # Validate password strength
    def clean_password1(self):
        password = self.cleaned_data.get("password1")

        if password:
            validate_password(password)

        return password


# ============================================================
# PROFILE PHOTO UPDATE FORM
# ============================================================

class ProfileForm(forms.ModelForm):

    photo = forms.ImageField(
        required=False,
        help_text="JPG, PNG or WEBP. Maximum 2 MB."
    )

    class Meta:
        model = Profile
        fields = ["photo"]

    def clean_photo(self):
        photo = self.cleaned_data.get("photo")
        return validate_profile_photo(photo)


# ============================================================
# USER INFORMATION UPDATE FORM
# ============================================================

class UserUpdateForm(forms.ModelForm):

    first_name = forms.CharField(
        required=True,
        min_length=2,
        max_length=50
    )

    last_name = forms.CharField(
        required=True,
        min_length=2,
        max_length=50
    )

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]

    def clean_first_name(self):
        name = self.cleaned_data.get("first_name", "").strip()

        if not name.replace(" ", "").isalpha():
            raise ValidationError(
                "First name must contain letters only."
            )

        return name

    def clean_last_name(self):
        name = self.cleaned_data.get("last_name", "").strip()

        if not name.replace(" ", "").isalpha():
            raise ValidationError(
                "Last name must contain letters only."
            )

        return name

    def clean_email(self):
        email = self.cleaned_data.get("email", "").strip().lower()

        if (
            User.objects.exclude(pk=self.instance.pk)
            .filter(email__iexact=email)
            .exists()
        ):
            raise ValidationError(
                "Email is already in use."
            )

        return email
