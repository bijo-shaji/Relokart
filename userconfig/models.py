from django.utils import timezone
from django.db import models


class CustomUser(models.Model):
    name = models.CharField(max_length=100, null=True)
    email = models.EmailField(null=True)
    phone = models.CharField(max_length=128, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    pincode = models.CharField(max_length=6, null=True, blank=True, default="000000")
    profilepic = models.ImageField(upload_to="myprofile/", null=True, blank=True)
    username = models.CharField(max_length=50, unique=True, null=True)
    password = models.CharField(max_length=128, null=True)
    is_user = models.BooleanField(default=True, null=True)
    is_seller = models.BooleanField(default=False, null=True)
    is_driver = models.BooleanField(default=False, null=True)

    def __str__(self):
        
        return self.username


class SellerRequest(models.Model):
    fullname = models.CharField(max_length=100, null=True)
    email = models.EmailField(null=True)
    username = models.CharField(max_length=50, unique=True, null=True)
    phone = models.CharField(max_length=15)
    partnership = models.CharField(max_length=128, blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"Seller Request by {self.username}"


class PaymentRecord(models.Model):
    payment_id = models.CharField(max_length=100)
    tracking_id = models.CharField(max_length=20)
    user_name = models.CharField(max_length=150)
    username = models.CharField(max_length=150, null=True)
    user_email = models.EmailField()
    user_contact = models.CharField(max_length=15)
    delivery_address = models.TextField(null=True)
    item_name = models.CharField(max_length=200)
    item_price = models.DecimalField(max_digits=10, decimal_places=2)
    ordered = models.BooleanField(default=True)
    out_for_delivery = models.BooleanField(default=False)
    delivered = models.BooleanField(default=False)
    caption = models.CharField(max_length=50, default="You booked this")
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.tracking_id} - {self.user_name} ({self.payment_id})"


class RoomPaymentRecord(models.Model):
    # Payment Details --------------------------------------------------
    payment_id = models.CharField(max_length=100)
    tracking_id = models.CharField(max_length=20)
    # Basic Details ----------------------------------------------------
    room_name = models.CharField(max_length=200)
    room_rent = models.DecimalField(max_digits=10, decimal_places=2)
    # Booking specifics
    num_days = models.PositiveIntegerField(default=1)
    num_rooms = models.PositiveIntegerField(default=1)
    # Payment status
    is_paid = models.BooleanField(default=False)
    # User Details -----------------------------------------------------
    user_name = models.CharField(max_length=150)
    username = models.CharField(max_length=150, null=True)
    user_email = models.EmailField()
    user_contact = models.CharField(max_length=15)
    user_address = models.TextField(null=True)
    # Boolean Fields ---------------------------------------------------
    room_booked = models.BooleanField(default=True)
    room_given = models.BooleanField(default=False)
    # Auto Capture Date ------------------------------------------------
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.tracking_id} - {self.user_name} ({self.payment_id})"
    
class ShoppingPaymentRecord(models.Model):
    # Payment Details --------------------------------------------------
    payment_id = models.CharField(max_length=100)
    tracking_id = models.CharField(max_length=20)
    # Basic Details ----------------------------------------------------
    product_name = models.CharField(max_length=200)
    product_price = models.DecimalField(max_digits=10, decimal_places=2)
    # Quantity was added via migration 0033_shoppingpaymentrecord_quantity.py
    quantity = models.PositiveIntegerField(default=1)
    # User Details -----------------------------------------------------
    user_name = models.CharField(max_length=150)
    username = models.CharField(max_length=150, null=True)
    user_email = models.EmailField()
    user_contact = models.CharField(max_length=15)
    user_address = models.TextField(null=True)
    # Boolean Fields ---------------------------------------------------
    product_ordered = models.BooleanField(default=True)
    product_shipped = models.BooleanField(default=False)
    product_on_the_way = models.BooleanField(default=False)
    product_delivered = models.BooleanField(default=False)
    # Auto Capture Date ------------------------------------------------
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.tracking_id} - {self.user_name} ({self.payment_id})"


class BookingPaymentRecord(models.Model):
    # Payment Details --------------------------------------------------
    payment_id = models.CharField(max_length=100, null=True)
    tracking_id = models.CharField(max_length=20, null=True)
    # Basic Details ----------------------------------------------------
    pickup_city = models.CharField(max_length=50, null=True)
    drop_city = models.CharField(max_length=50, null=True)
    pickup_date = models.DateField(default=timezone.localdate)
    quantity = models.PositiveIntegerField(default=0)
    weight = models.CharField(max_length=50, null=True)
    caption = models.CharField(max_length=50, default="You booked this")
    fare = models.DecimalField(max_digits=10, decimal_places=2)
    # Boolean Fields ---------------------------------------------------
    luggage_picked = models.BooleanField(default=False)
    luggage_on_the_way = models.BooleanField(default=False)
    luggage_delivered = models.BooleanField(default=False)
    # User Details -----------------------------------------------------
    user_name = models.CharField(max_length=150, null=True)
    username = models.CharField(max_length=150, null=True)
    user_email = models.EmailField()
    user_contact = models.CharField(max_length=15, null=True)
    # Auto Capture Date ------------------------------------------------
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user_name}"
