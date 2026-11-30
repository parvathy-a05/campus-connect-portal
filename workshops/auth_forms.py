
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile


class SignUpForm(UserCreationForm):

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

    def clean_email(self):
        email = self.cleaned_data.get('email')

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "This email is already registered."
            )

        return email


class ProfileUpdateForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ['profile_image']

    def clean_profile_image(self):
        image = self.cleaned_data.get('profile_image')

        if image:
            allowed_extensions = ['jpg', 'jpeg', 'png']
            extension = image.name.rsplit('.', 1)[-1].lower()

            if extension not in allowed_extensions:
                raise forms.ValidationError(
                    "Only JPG, JPEG and PNG images are allowed."
                )

            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError(
                    "Image size must be below 2 MB."
                )

        return image
