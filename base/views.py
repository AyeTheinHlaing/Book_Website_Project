from django.shortcuts import render,get_object_or_404,redirect
from .models import Categories,Books,Borrower
from .forms import Borrower_form


# Create your views here.
def home(request):
    return render(request,'pages/home.html')

def books(request):
    books=Books.objects.all().order_by('-id')
    context={'books':books}
    return render(request,'pages/books.html',context)

def categories(request):
    categories=Categories.objects.all()
    context={'categories':categories}
    return render(request,'pages/categories.html',context)

def authors(request):
    return render(request,'pages/authors.html')


def about(request):
    return render(request,'pages/about.html')

def books_details(request,id):
    books_details=get_object_or_404(Books,id=id)
    context={'books_details':books_details}
    return render(request,'pages/books_details.html',context)

def books_category(request,id):
    category=get_object_or_404(Categories,id=id)
    categories=Categories.objects.all()
    books=Books.objects.filter(category=category)
    context={
        'category':category,
        'categories':categories,
        'books':books
    }
    return render(request,'pages/books_category.html',context)


def search(request):
    categories = Categories.objects.all()

    search = request.GET.get('search')

   

    if search:
        books = Books.objects.filter(title__icontains=search)

    context = {
        'categories': categories,
        'books': books
    }

    return render(request, 'pages/search.html', context)

def create_book_Borrower(request):
    form = Borrower_form()
    if request.method == 'POST':
        form = Borrower_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect ('about')
    books=Borrower.objects.all()
    context={'form':form,'books':books }
    return render(request,'pages/create_boorower.html',context)

def create_edit(request,id):
    borrower=get_object_or_404(Borrower,id=id)

    form = Borrower_form(instance=borrower)
    if request.method == 'POST':
        form = Borrower_form(request.POST,instance=borrower)
        if form.is_valid():
            form.save()
            return redirect ('about')
    books=Borrower.objects.all()
    context={'form':form,'books':books }
    return render(request,'pages/edit.html',context)


def create_delete(request,id):
    borrower=get_object_or_404(Borrower,id=id)
    borrower.delete()
    
    return redirect ('about')
    
    



    

