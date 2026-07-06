from django.db import models
from django.contrib.auth.models import User
from datetime import date


class Accommodation(models.Model):
    # Basic Details
    name = models.CharField(max_length=200, null=True, blank=True)
    location = models.CharField(max_length=200, null=True, blank=True)
    category = models.CharField(max_length=50, null=True, blank=True)
    owner_name = models.CharField(max_length=200, null=True, blank=True)

    # Availability Details
    rooms = models.IntegerField(null=True, blank=True, default=0)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0.0)
    rent = models.IntegerField(null=True, blank=True, default=0)
    contact = models.CharField(max_length=15, null=True, blank=True)
   
    # Images
    image_1 = models.ImageField(upload_to="accommodations/", null=True, blank=True)
    image_2 = models.ImageField(upload_to="accommodations/", null=True, blank=True)

    # Location & Description
    map_url = models.URLField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)

    # soft-delete
    is_active = models.BooleanField(default=False)

    # Who created
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return self.name


class ShoppingItem(models.Model):

    # Basic Details
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    
    # Other Details
    price = models.IntegerField(null=True, blank=True, default=0)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0.0)
    items_left = models.IntegerField(null=True, blank=True, default=0)
    caption = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)

    # Images
    image_1 = models.ImageField(upload_to="shopping/", null=True, blank=True)
    image_2 = models.ImageField(upload_to="shopping/", null=True, blank=True)
    image_3 = models.ImageField(upload_to="shopping/", null=True, blank=True)

    # soft-delete
    is_active = models.BooleanField(default=False)

    # Who created
    get_username = models.CharField(max_length=100, null=True, blank=True)

    # Role of creator
    get_user_role = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        choices=[("admin", "Admin"), ("user", "User"), ("seller", "Seller")],
    )

    def __str__(self):
        return self.name


class Seller(models.Model):

    # Link each seller to a unique normal user
    username = models.CharField(max_length=150, unique=True)

    # Basic Details
    name = models.CharField(max_length=150)
    shop_name = models.CharField(max_length=150)
    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    gst_number = models.CharField(max_length=30, blank=True, null=True)

    # Flag to indicate whether the user has been approved as a seller by admin
    is_seller = models.BooleanField(default=False)

    # Who created
    created_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True
    )

    def __str__(self):
        return f"{self.name} - {self.shop_name}"
