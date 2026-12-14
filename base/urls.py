from django.urls import path
from .import views
urlpatterns=[
    path('',views.home,name='home'),
    path('books/',views.books,name='books'),
    path('categories/',views.categories,name='categories'),
    path('authors/',views.authors,name='authors'),
    path('about/',views.about,name='about'),
    path('books/<int:id>/',views.books_details,name='books_details'),
    path('category/<int:id>/',views.books_category,name='books_category'),
    path('search/',views.search,name='search'),
    path('about/boorower_form/',views.create_book_Borrower,name='create_book_Borrower'),
    path('about/boorower_form/edit/<int:id>/',views.create_edit,name='create_edit'),
    path('about/boorower_form/delete/<int:id>/',views.create_delete,name='create_delete'),
        
    
    
    
    ]
