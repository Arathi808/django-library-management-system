from django import forms #Imports Django's form functionality.
from .models import Book #Imports our Book model.
from django.core.exceptions import ValidationError
from datetime import date

class BookForm(forms.ModelForm): #Creates a form using our existing Book model.

    class Meta:
        model = Book #Connects the form to the Book model.
        fields = '__all__' #Includes all model fields in the form.

    def clean_isbn(self):
        isbn = self.cleaned_data['isbn']

        if not isbn.isdigit() or len(isbn) not in [10, 13]:
            raise ValidationError("ISBN must contain exactly 10 or 13 digits.")

        return isbn

    def clean_published_year(self):
        year = self.cleaned_data['published_year'] #cleaned_data contains the values entered by the user after Django's initial validation.We store the entered publication year in the variable year.

        if year <= 0 or year > date.today().year:
            raise ValidationError("Enter a valid publication year.")

        return year