
from django import forms
from django.utils import timezone
from .models import Workshop


class WorkshopForm(forms.ModelForm):

    class Meta:
        model = Workshop
        fields = [
            'title',
            'speaker_name',
            'session_date',
            'venue',
            'seat_limit',
            'description'
        ]

        widgets = {
            'session_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'}
            ),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if not title or not title[0].isalpha():
            raise forms.ValidationError(
                "Workshop title must start with a letter."
            )

        return title

    def clean_session_date(self):
        session_date = self.cleaned_data.get('session_date')

        if session_date and session_date <= timezone.now():
            raise forms.ValidationError(
                "Workshop date must be in the future."
            )

        return session_date

    def clean_seat_limit(self):
        seat_limit = self.cleaned_data.get('seat_limit')

        if seat_limit is not None and seat_limit <= 0:
            raise forms.ValidationError(
                "Seat limit must be greater than zero."
            )

        return seat_limit
