from django.contrib import admin

# Register your models here.
from .models import Categories,Books
admin.site.register(Categories)
admin.site.register(Books)

