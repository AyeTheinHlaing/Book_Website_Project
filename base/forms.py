from django import forms
from .models import Borrower

class Borrower_form(forms.ModelForm):
    class Meta:
        model = Borrower
        fields = '__all__'

        widgets = {
    'name': forms.TextInput(attrs={
        'placeholder': 'Enter your name',
        'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100 outline-none transition'
    }),

    'email': forms.EmailInput(attrs={
        'placeholder': 'Enter your email',
        'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100 outline-none transition'
    }),

    'address': forms.TextInput(attrs={
        'placeholder': 'Enter your address',
        'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100 outline-none transition'
    }),

    'book_borrowing_date': forms.DateInput(attrs={
        'type': 'date',
        'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100 outline-none transition'
    }),

    'book_return_date': forms.DateInput(attrs={
        'type': 'date',
        'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100 outline-none transition'
    }),

    'book_type': forms.TextInput(attrs={
        'placeholder': 'Enter book type',
        'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100 outline-none transition'
    }),

    'remark': forms.TextInput(attrs={
        'placeholder': 'Enter remark',
        'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-lg focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100 outline-none transition'
    }),
}
