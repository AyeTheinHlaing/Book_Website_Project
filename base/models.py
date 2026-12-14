from django.db import models

# Create your models here.
class Categories(models.Model):
    title=models.CharField(max_length=225)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name='Categories'
        verbose_name_plural='Categories'

    def __str__(self):
        return self.title


class Books(models.Model):
    title=models.CharField(max_length=225)
    content=models.TextField()
    image=models.ImageField(upload_to='books.images/')
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    pub_date=models.DateTimeField(auto_now_add=True)
    category=models.ForeignKey(Categories,on_delete=models.CASCADE,blank=True,null=True)
    
    class Meta:
        verbose_name='Books'
        verbose_name_plural='Books'

    def __str__(self):
        return self.title        

class Borrower(models.Model):
    name=models.CharField(max_length=225)
    address=models.CharField(max_length=225)
    email=models.CharField(max_length=225)
    book_borrowing_date=models.DateField()
    book_return_date=models.DateField()
    book_type=models.CharField(max_length=225)
    remark=models.CharField(max_length=225)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta:
            verbose_name='Borrower'
            verbose_name_plural='Borrower'
    
    def __str__(self):
            return self.name        
     