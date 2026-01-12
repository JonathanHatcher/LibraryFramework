from django.db import models

# Book Model
class Book(models.Model):
    author = models.CharField(max_length=255)  # Author name
    title = models.CharField(max_length=255)  # Book title
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Price of the book

    def __str__(self):
        return f"{self.title} by {self.author}"

# Branch Model
class Branch(models.Model):
    name = models.CharField(max_length=255)  # Branch name
    address = models.CharField(max_length=255)  # Address
    city = models.CharField(max_length=100)  # City
    state = models.CharField(max_length=100)  # State
    zip = models.CharField(max_length=20)  # ZIP code
    phone = models.CharField(max_length=20)  # Contact phone number

    def __str__(self):
        return f"{self.name} - {self.city}, {self.state}"

# Inventory Model
class Inventory(models.Model):
    book_code = models.ForeignKey(Book, on_delete=models.CASCADE)  # Reference to Book model
    branch_code = models.ForeignKey(Branch, on_delete=models.CASCADE)  # Reference to Branch model
    quantity = models.PositiveIntegerField()  # Quantity of the book available

    class Meta:
        unique_together = ('book_code', 'branch_code')  # Composite primary key

    def __str__(self):
        return f"{self.book_code.title} at {self.branch_code.name} - Qty: {self.quantity}"


# Create your models here.
