from django.db import models

# Create your models here.
class Admin(models.Model):
    name = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    email = models.EmailField(unique=True)


    def __str__(self):
        return self.name 



# 1️⃣ House Type Category
class HouseCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# 2️⃣ Product Category
class ProductCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# 3️⃣ Products
class Products(models.Model):
    category = models.ForeignKey(
        ProductCategory,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to="products/")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# 4️⃣ House Features
class HouseFeature(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name