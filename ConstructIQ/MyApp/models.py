from django.db import models
from AdminApp.models import HouseCategory, HouseFeature


class Register(models.Model):
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    user_type = models.CharField(max_length=50,default='user')

    def __str__(self):
        return self.name

class Engineer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    profile_image = models.ImageField(upload_to='engineers/profile/', null=True)
    id_proof = models.ImageField(upload_to='engineers/id/', null=True)
    status = models.CharField(max_length=50,default='pending')
    user_type = models.CharField(max_length=50,default='engineer')
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name




class EngineerWork(models.Model):

    engineer = models.ForeignKey(Engineer, on_delete=models.CASCADE)

    project_name = models.CharField(max_length=200)

    category = models.ForeignKey(
        HouseCategory,
        on_delete=models.SET_NULL,
        null=True
    )

    cent = models.DecimalField(max_digits=10, decimal_places=2)

    squarefeet = models.IntegerField()

    expected_amount = models.DecimalField(max_digits=12, decimal_places=2)

    total_amount = models.DecimalField(max_digits=12, decimal_places=2)

    additional_features = models.ManyToManyField(
        HouseFeature,
        blank=True
    )



    time_duration = models.CharField(max_length=100)

    property_image = models.ImageField(upload_to="properties/")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.project_name


class WorkImages(models.Model):

    work = models.ForeignKey(
        EngineerWork,
        on_delete=models.CASCADE,
        related_name="images"
    )

    image = models.ImageField(upload_to="work_images/")
    