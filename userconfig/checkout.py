# from django.conf import settings
# from django.shortcuts import render, redirect
# from django.contrib import messages
# from .models import (
#     PaymentRecord,
#     BookingPaymentRecord,
#     ShoppingPaymentRecord,
#     RoomPaymentRecord,
# )
# import razorpay, random, string
# from urllib.parse import urlencode
# from django.core.mail import send_mail


# # def start_payment(request):
# #     if request.method == "POST":
# #         user_name = request.POST.get("name", "")
# #         username = request.POST.get("username", "")
# #         user_email = request.POST.get("email", "")
# #         user_contact = request.POST.get("phone", "")
# #         delivery_address = request.POST.get("delivery_address", "")

# #         item_name = request.POST.get("item_name", "")
# #         item_price = request.POST.get("item_price", "")

# #         params = {
# #             "name": user_name,
# #             "username": username,
# #             "email": user_email,
# #             "phone": user_contact,
# #             "delivery_address": delivery_address,
# #             "item_name": item_name,
# #             "item_price": item_price,
# #         }

# #         if not all([user_name, username, user_email, user_contact]):
# #             messages.error(request, "All fields are required.")
# #             return redirect("userconfig:index")

# #         amount_in_paise = int(float(item_price) * 100) if item_price else 10

# #         client = razorpay.Client(
# #             auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
# #         )

# #         callback_url = (
# #             f"http://127.0.0.1:8000/user/payment-success/?{urlencode(params)}"
# #         )

# #         payment_link = client.payment_link.create(
# #             {
# #                 "amount": amount_in_paise,
# #                 "currency": "INR",
# #                 "description": item_name,
# #                 "customer": {
# #                     "name": user_name,
# #                     "email": user_email,
# #                     "contact": user_contact,
# #                 },
# #                 "notify": {"sms": True, "email": True},
# #                 "callback_url": callback_url,
# #                 "callback_method": "get",
# #             }
# #         )
# #         return redirect(payment_link["short_url"])


# # def generate_tracking_id():
# #     while True:
# #         first_two_digits = "44"
# #         remaining_digits = "".join(random.choices(string.digits, k=10))
# #         tracking_id = first_two_digits + remaining_digits
# #         if not PaymentRecord.objects.filter(tracking_id=tracking_id).exists():
# #             return tracking_id


# # def payment_success(request):
# #     payment_id = request.GET.get("razorpay_payment_id", "")

# #     tracking_id = generate_tracking_id()

# #     user_name = request.GET.get("name", "")
# #     username = request.GET.get("username", "")
# #     user_email = request.GET.get("email", "")
# #     user_contact = request.GET.get("phone", "")
# #     delivery_address = request.GET.get("delivery_address", "")

# #     item_name = request.GET.get("item_name", "")
# #     item_price = float(request.GET.get("item_price", "") or 0.00)

# #     PaymentRecord.objects.create(
# #         payment_id=payment_id,
# #         tracking_id=tracking_id,
# #         user_name=user_name,
# #         username=username,
# #         user_email=user_email,
# #         user_contact=user_contact,
# #         delivery_address=delivery_address,
# #         item_name=item_name,
# #         item_price=item_price,
# #     )

# #     subject = "(LG)Payment Confirmation - Relokart"
# #     body = (
# #         f"Dear {user_name}, \n\n"
# #         f"Thank you for your payment. Your transaction has been successfully processed.\n\n"
# #         f"Here are your details:\n\n"
# #         f"- Tracking ID: {tracking_id}\n\n"
# #         f"- Payment ID: {payment_id}\n\n"
# #         f"- Payment Status: Successful\n\n"
# #         f"You can use the Tracking ID to check the status of your booking at any time.\n\n"
# #         f"If you have any questions or need support, feel free to contact our team.\n\n"
# #         f"Best regards, \n"
# #         f"The Relokart Team."
# #     )

# #     send_mail(
# #         subject,
# #         body,
# #         settings.EMAIL_HOST_USER,  
# #         [user_email],  
# #         fail_silently=False,
# #     )

# #     messages.success(
# #         request,
# #         "Your payment was successful. "
# #         "A confirmation email with tracking details has been sent to your registered email address.",
# #     )

# #     return render(
# #         request,
# #         "userconfig/payment/success.html",
# #         {
# #             "payment_id": payment_id,
# #             "tracking_id": tracking_id,
# #             "user_name": user_name,
# #             "username": username,
# #             "user_email": user_email,
# #             "user_contact": user_contact,
# #             "delivery_address": delivery_address,
# #             "item_name": item_name,
# #             "item_price": item_price,
# #         },
# #     )


# # /=================================================================================================================================/
# # /===== SHOPPING PAYMENT SECTION ==================================================================================================/
# # /=================================================================================================================================/


# def start_shopping_payment(request):
#     if request.method == "POST":
#         user_name = request.POST.get("user_name", "")
#         username = request.POST.get("username", "")
#         user_email = request.POST.get("user_email", "")
#         user_contact = request.POST.get("user_contact", "")
#         user_address = request.POST.get("user_address", "")

#         # Booking item ie; Hostel or Product
#         product_name = request.POST.get("product_name", "")
#         product_price = request.POST.get("product_price", "")

#         params = {
#             "user_name": user_name,
#             "username": username,
#             "user_email": user_email,
#             "user_contact": user_contact,
#             "user_address": user_address,
#             # --------------------------------------------------/
#             "product_name": product_name,
#             "product_price": product_price,
#         }

#         if not all([user_name, username, user_email, user_contact]):
#             messages.error(request, "All fields are required.")
#             return redirect("userconfig:index")

#         amount_in_paise = int(float(product_price) * 100) if product_price else 100

#         client = razorpay.Client(
#             auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
#         )

#         callback_url = (
#             f"http://127.0.0.1:8000/user/shopping-success/?{urlencode(params)}"
#         )

#         payment_link = client.payment_link.create(
#             {
#                 "amount": amount_in_paise,
#                 "currency": "INR",
#                 "description": product_name,
#                 "customer": {
#                     "name": user_name,
#                     "email": user_email,
#                     "contact": user_contact,
#                 },
#                 "notify": {"sms": True, "email": True},
#                 "callback_url": callback_url,
#                 "callback_method": "get",
#             }
#         )
#         return redirect(payment_link["short_url"])


# # /---------------------------------------------------------------------------------------------------------------------------------/
# # Generate 'SHOPPING ID' for Shopping
# # /---------------------------------------------------------------------------------------------------------------------------------/


# def shopping_products_id():
#     while True:
#         first_two_digits = "66"
#         remaining_digits = "".join(random.choices(string.digits, k=10))
#         shopping_id = first_two_digits + remaining_digits

#         # ===============================================================================
#         # Check whether respective 'Booking ID' exists in Model as Tracking ID
#         if not ShoppingPaymentRecord.objects.filter(tracking_id=shopping_id).exists():
#             return shopping_id


# # /------------------------------------------------------------------------------------------------------------------------------/
# # Payment success page
# # /------------------------------------------------------------------------------------------------------------------------------/


# def shopping_payment_success(request):
#     payment_id = request.GET.get("razorpay_payment_id", "")

#     tracking_id = shopping_products_id()

#     # Get user info from session
#     user_name = request.GET.get("user_name", "")
#     username = request.GET.get("username", "")
#     user_email = request.GET.get("user_email", "")
#     user_contact = request.GET.get("user_contact", "")
#     user_address = request.GET.get("user_address", "")

#     # Booking item ie; Hostel or Product
#     product_name = request.GET.get("product_name", "")
#     product_price = float(request.GET.get("product_price", "") or 0.00)

#     ShoppingPaymentRecord.objects.create(
#         payment_id=payment_id,
#         tracking_id=tracking_id,
#         user_name=user_name,
#         username=username,
#         user_email=user_email,
#         user_contact=user_contact,
#         user_address=user_address,
#         # -----------------------------
#         product_name=product_name,
#         product_price=product_price,
#     )

#     subject = "(SHP)Payment Confirmation - Relokart"
#     body = (
#         f"Dear {user_name}, \n\n"
#         f"Thank you for your payment. Your transaction has been successfully processed.\n\n"
#         f"Here are your details:\n\n"
#         f"- Tracking ID: {tracking_id}\n\n"
#         f"- Payment ID: {payment_id}\n\n"
#         f"- Payment Status: Successful\n\n"
#         f"You can use the Tracking ID to check the status of your Shopping at any time.\n\n"
#         f"If you have any questions or need support, feel free to contact our team.\n\n"
#         f"Best regards, \n"
#         f"The Relokart Team."
#     )

#     # Send the success email
#     send_mail(
#         subject,
#         body,
#         settings.EMAIL_HOST_USER,  # From email
#         [user_email],  # To email
#         fail_silently=False,
#     )

#     messages.success(
#         request,
#         "Your payment was successful. "
#         "A confirmation email with tracking details has been sent to your registered email address.",
#     )

#     return render(
#         request,
#         "userconfig/shopping/shopping_success.html",
#         {
#             "payment_id": payment_id,
#             "tracking_id": tracking_id,
#             "user_name": user_name,
#             "username": username,
#             "user_email": user_email,
#             "user_contact": user_contact,
#             "user_address": user_address,
#             "product_name": product_name,
#             "product_price": product_price,
#         },
#     )


# # /=================================================================================================================================/
# # /===== LUGGAGE BOOKING SECTION ===================================================================================================/
# # /=================================================================================================================================/


# def start_booking(request):
#     if request.method == "POST":
#         pickup_city = request.POST.get("pickup_city", "")
#         drop_city = request.POST.get("drop_city", "")
#         pickup_date = request.POST.get("pickup_date", "")

#         quantity = int(request.POST.get("quantity") or 0)
#         weight = int(request.POST.get("weight") or 30)
#         fare = float(request.POST.get("fare") or 10)

#         try:
#             fare = float(request.POST.get("fare") or 10.00)
#         except (ValueError, TypeError):
#             fare = 10.00

#         # User Hidden Details
#         user_name = request.POST.get("user_name", "")
#         username = request.POST.get("username", "")
#         user_email = request.POST.get("user_email", "")
#         user_contact = request.POST.get("user_contact", "")

#         params = {
#             "user_name": user_name,
#             "username": username,
#             "user_email": user_email,
#             "user_contact": user_contact,
#             # =============================
#             "pickup_city": pickup_city,
#             "drop_city": drop_city,
#             "pickup_date": pickup_date,
#             "quantity": quantity,
#             "weight": weight,
#             "fare": fare,
#         }

#         if not all([user_name, username, user_email, user_contact]):
#             messages.error(request, "All fields are required.")
#             return redirect("userconfig:index")

#         amount_in_paise = int(float(fare) * 100) if fare else 100

#         client = razorpay.Client(
#             auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
#         )

#         callback_url = (
#             f"http://127.0.0.1:8000/user/booking-success/?{urlencode(params)}"
#         )

#         payment_link = client.payment_link.create(
#             {
#                 "amount": amount_in_paise,
#                 "currency": "INR",
#                 "description": f"Luggage Booking from {pickup_city} to {drop_city}",
#                 "customer": {
#                     "name": user_name,
#                     "email": user_email,
#                     "contact": user_contact,
#                 },
#                 # =================================================================
#                 "notify": {"sms": True, "email": True},
#                 "callback_url": callback_url,
#                 "callback_method": "get",
#             }
#         )

#         return redirect(payment_link["short_url"])


# def luggage_booking_id():
#     while True:
#         first_two_digits = "22"
#         remaining_digits = "".join(random.choices(string.digits, k=10))
#         booking_id = first_two_digits + remaining_digits

#         # ===============================================================================
#         # Check whether respective 'Booking ID' exists in Model as Tracking ID
#         if not BookingPaymentRecord.objects.filter(tracking_id=booking_id).exists():
#             return booking_id


# def booking_success(request):
#     payment_id = request.GET.get("razorpay_payment_id", "")

#     tracking_id = luggage_booking_id()

#     # Get user info from session
#     user_name = request.GET.get("user_name", "")
#     username = request.GET.get("username", "")
#     user_email = request.GET.get("user_email", "")
#     user_contact = request.GET.get("user_contact", "")

#     # Booking item
#     pickup_city = request.GET.get("pickup_city", "")
#     drop_city = request.GET.get("drop_city", "")
#     pickup_date = request.GET.get("pickup_date", "")
#     quantity = request.GET.get("quantity")
#     weight = request.GET.get("weight")
#     fare = request.GET.get("fare")

#     BookingPaymentRecord.objects.create(
#         payment_id=payment_id,
#         tracking_id=tracking_id,
#         user_name=user_name,
#         username=username,
#         user_email=user_email,
#         user_contact=user_contact,
#         # -----------------------------
#         pickup_city=pickup_city,
#         drop_city=drop_city,
#         pickup_date=pickup_date,
#         quantity=quantity,
#         weight=weight,
#         fare=fare,
#     )

#     subject = "(BKG)Payment Confirmation - Relokart"
#     body = (
#         f"Dear {user_name}, \n\n"
#         f"Thank you for your payment. Your transaction has been successfully processed.\n\n"
#         f"Here are your details:\n\n"
#         f"- Tracking ID: {tracking_id}\n\n"
#         f"- Payment ID: {payment_id}\n\n"
#         f"- Payment Status: Successful\n\n"
#         f"You can use the Tracking ID to check the status of your booking at any time.\n\n"
#         f"If you have any questions or need support, feel free to contact our team.\n\n"
#         f"Best regards, \n"
#         f"The Relokart Team."
#     )

#     # Send the success email
#     send_mail(
#         subject,
#         body,
#         settings.EMAIL_HOST_USER,   # From email
#         [user_email],               # To email
#         fail_silently=False,
#     )

#     messages.success(
#         request,
#         "Your payment was successful. "
#         "A confirmation email with tracking details has been sent to your registered email address.",
#     )

#     return render(
#         request,
#         # Renders to a 'Payment Success' page only for booking requests
#         "userconfig/booking/booking_success.html",
#         {
#             "payment_id": payment_id,
#             "tracking_id": tracking_id,
#             "user_name": user_name,
#             "username": username,
#             "user_email": user_email,
#             "user_contact": user_contact,
#             "pickup_city": pickup_city,
#             "drop_city": drop_city,
#             "pickup_date": pickup_date,
#             "quantity": quantity,
#             "weight": weight,
#             "fare": fare,
#         },
#     )


# # /=================================================================================================================================/
# # /===== ROOM BOOKING SECTION ===================================================================================================/
# # /=================================================================================================================================/


# def start_room_booking(request):
#     if request.method == "POST":
#         user_name = request.POST.get("user_name", "")
#         username = request.POST.get("username", "")
#         user_email = request.POST.get("user_email", "")
#         user_contact = request.POST.get("user_contact", "")
#         user_address = request.POST.get("user_address", "")

#         # Booking a Hostel
#         room_name = request.POST.get("room_name", "")
#         room_rent = request.POST.get("room_rent", "")

#         params = {
#             "user_name": user_name,
#             "username": username,
#             "user_email": user_email,
#             "user_contact": user_contact,
#             "user_address": user_address,
#             # ----------------------------
#             "room_name": room_name,
#             "room_rent": room_rent,
#         }

#         if not all([user_name, username, user_email, user_contact]):
#             messages.error(request, "All fields are required")
#             return redirect("userconfig:index")

#         amount_in_paise = int(float(room_rent) * 100) if room_rent else 100

#         client = razorpay.Client(
#             auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
#         )

#         callback_url = (
#             f"http://127.0.0.1:8000/user/room-booking-success/?{urlencode(params)}"
#         )

#         print("CALLBACK URL:", callback_url)


#         payment_link = client.payment_link.create(
#             {
#                 "amount": amount_in_paise,
#                 "currency": "INR",
#                 "description": room_name,
#                 "customer": {
#                     "name": user_name,
#                     "email": user_email,
#                     "contact": user_contact,
#                 },
#                 "notify": {"sms": True, "email": True},
#                 "callback_url": callback_url,
#                 "callback_method": "get",
#             }
#         )
#         return redirect(payment_link["short_url"])


# # Generate random tracking IDs '44' series & '22' series
# # ---------------------------------------------------------------------------------------------------------------------------/
# def room_booking_id():
#     while True:
#         first_two_digits = "44"
#         remaining_digits = "".join(random.choices(string.digits, k=10))
#         room_booking_id = first_two_digits + remaining_digits
#         if not RoomPaymentRecord.objects.filter(tracking_id=room_booking_id).exists():
#             return room_booking_id


# # Rooms Payment success page
# # ----------------------------------------------------------------------------------------------------------------------------/
# def room_booking_success(request):
#     payment_id = request.GET.get("razorpay_payment_id", "")

#     tracking_id = room_booking_id()

#     # Get user info from parameters
#     user_name = request.GET.get("user_name") 
#     username = request.GET.get("username", "")
#     user_email = request.GET.get("user_email") 
#     user_contact = request.GET.get("user_contact") 
#     user_address = request.GET.get("user_address", "") 

#     # Booking item ie; Hostel or Product
#     room_name = request.GET.get("room_name", "")
#     room_rent = float(request.GET.get("room_rent", "") or 0.00)
    
#     RoomPaymentRecord.objects.create(
#         payment_id=payment_id,
#         tracking_id=tracking_id,
#         user_name=user_name,
#         username=username,
#         user_email=user_email,
#         user_contact=user_contact,
#         user_address=user_address,
#         # -----------------------------
#         room_name=room_name,
#         room_rent=room_rent,
#     )

#     subject = "(ACM)Payment Confirmation - Relokart"
#     body = (
#         f"Dear {user_name}, \n\n"
#         f"Thank you for your payment. Your transaction has been successfully processed.\n\n"
#         f"Here are your details:\n\n"
#         f"- Tracking ID: {tracking_id}\n\n"
#         f"- Payment ID: {payment_id}\n\n"
#         f"- Payment Status: Successful\n\n"
#         f"You can use the Tracking ID to check the status of your booking at any time.\n\n"
#         f"If you have any questions or need support, feel free to contact our team.\n\n"
#         f"Best regards, \n"
#         f"The Relokart Team."
#     )

#     # Send the success email
#     send_mail(
#         subject,
#         body,
#         settings.EMAIL_HOST_USER,  # From email
#         [user_email],  # To email
#         fail_silently=False,
#     )

#     messages.success(
#         request,
#         "Your payment was successful. "
#         "A confirmation email with tracking details has been sent to your registered email address",
#     )

#     return render(
#         request,
#         "userconfig/rooms/room_booking_success.html",
#         {
#             "payment_id": payment_id,
#             "tracking_id": tracking_id,
#             "user_name": user_name,
#             "username": username,
#             "user_email": user_email,
#             "user_contact": user_contact,
#             # ----------------------------------
#             "user_address": user_address,
#             "room_name": room_name,
#             "room_rent": room_rent,
#         },
#     )
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import (
    PaymentRecord,
    BookingPaymentRecord,
    ShoppingPaymentRecord,
    RoomPaymentRecord,
)
import razorpay, random, string
import re
from urllib.parse import urlencode
from django.core.mail import send_mail # Keep import, but won't be used for success views


# /=================================================================================================================================/
# /===== SHOPPING PAYMENT SECTION ==================================================================================================/
# /=================================================================================================================================/


def start_shopping_payment(request):
    # Retrieve the temporary ID saved from the processing view in views.py
    shopping_order_id = request.session.get("shopping_order_id")

    # Handle missing session data 
    if not shopping_order_id:
        messages.error(request, "Order session expired or incomplete. Please start over.")
        return redirect("userconfig:shop")

    try:
        # Fetch data directly from the temporary database record (safe source)
        temp_record = get_object_or_404(ShoppingPaymentRecord, id=shopping_order_id)
        
        # Use the data from the temporary record to build payment link
        user_name = temp_record.user_name
        username = temp_record.username
        user_email = temp_record.user_email
        user_contact = temp_record.user_contact
        user_address = temp_record.user_address
        product_name = temp_record.product_name
        product_price = temp_record.product_price # This is the calculated TOTAL price

    except ShoppingPaymentRecord.DoesNotExist:
        messages.error(request, "Invalid order data found.")
        return redirect("userconfig:shop")

    
    # --- RAZORPAY INITIATION LOGIC ---
    
    product_price_float = float(product_price)
    amount_in_paise = int(product_price_float * 100) if product_price_float else 100

    # Sanitize contact: Razorpay requires contact length between 8 and 14 digits
    def sanitize_contact(raw_contact):
        if not raw_contact:
            return None
        digits = re.sub(r"\D", "", raw_contact)
        if 8 <= len(digits) <= 14:
            return digits
        return None

    sanitized_contact = sanitize_contact(user_contact)

    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    params = {
        # Pass back data for success page creation
        "user_name": user_name,
        "username": username,
        "user_email": user_email,
        "user_contact": user_contact,
        "user_address": user_address,
        "product_name": product_name,
        "product_price": product_price,
    }

    callback_url = (
        f"http://127.0.0.1:8000/user/shopping-success/?{urlencode(params)}"
    )

    # Build customer dict only with valid contact
    customer = {"name": user_name, "email": user_email}
    if sanitized_contact:
        customer["contact"] = sanitized_contact

    notify_opts = {"email": True, "sms": bool(sanitized_contact)}

    payment_link = client.payment_link.create(
        {
            "amount": amount_in_paise,
            "currency": "INR",
            "description": product_name,
            "customer": customer,
            "notify": notify_opts,
            "callback_url": callback_url,
            "callback_method": "get",
        }
    )
    return redirect(payment_link["short_url"])
# /---------------------------------------------------------------------------------------------------------------------------------/
# Generate 'SHOPPING ID' for Shopping
# /---------------------------------------------------------------------------------------------------------------------------------/


def shopping_products_id():
    while True:
        first_two_digits = "66"
        remaining_digits = "".join(random.choices(string.digits, k=10))
        shopping_id = first_two_digits + remaining_digits

        # ===============================================================================
        # Check whether respective 'Booking ID' exists in Model as Tracking ID
        if not ShoppingPaymentRecord.objects.filter(tracking_id=shopping_id).exists():
            return shopping_id


# /------------------------------------------------------------------------------------------------------------------------------/
# Payment success page
# /------------------------------------------------------------------------------------------------------------------------------/


def shopping_payment_success(request):
    payment_id = request.GET.get("razorpay_payment_id", "")

    tracking_id = shopping_products_id()

    # Get user info from session
    user_name = request.GET.get("user_name", "")
    username = request.GET.get("username", "")
    user_email = request.GET.get("user_email", "")
    user_contact = request.GET.get("user_contact", "")
    user_address = request.GET.get("user_address", "")

    # Booking item ie; Hostel or Product
    product_name = request.GET.get("product_name", "")
    product_price = float(request.GET.get("product_price", "") or 0.00)

    ShoppingPaymentRecord.objects.create(
        payment_id=payment_id,
        tracking_id=tracking_id,
        user_name=user_name,
        username=username,
        user_email=user_email,
        user_contact=user_contact,
        user_address=user_address,
        # -----------------------------
        product_name=product_name,
        product_price=product_price,
    )

    # --- EMAIL DISABLED AS REQUESTED ---
    # subject = "(SHP)Payment Confirmation - Relokart"
    # body = (
    #     f"Dear {user_name}, \n\n"
    #     f"Thank you for your payment. Your transaction has been successfully processed.\n\n"
    #     f"Here are your details:\n\n"
    #     f"- Tracking ID: {tracking_id}\n\n"
    #     f"- Payment ID: {payment_id}\n\n"
    #     f"- Payment Status: Successful\n\n"
    #     f"You can use the Tracking ID to check the status of your Shopping at any time.\n\n"
    #     f"If you have any questions or need support, feel free to contact our team.\n\n"
    #     f"Best regards, \n"
    #     f"The Relokart Team."
    # )

    # # Send the success email
    # send_mail(
    #     subject,
    #     body,
    #     settings.EMAIL_HOST_USER,  # From email
    #     [user_email],  # To email
    #     fail_silently=False,
    # )
    # --- END EMAIL DISABLED ---

    messages.success(
        request,
        "Your payment was successful. "
        "A confirmation record has been created for tracking.",
    )

    return render(
        request,
        "userconfig/shopping/shopping_success.html",
        {
            "payment_id": payment_id,
            "tracking_id": tracking_id,
            "user_name": user_name,
            "username": username,
            "user_email": user_email,
            "user_contact": user_contact,
            "user_address": user_address,
            "product_name": product_name,
            "product_price": product_price,
        },
    )


# /=================================================================================================================================/
# /===== LUGGAGE BOOKING SECTION ===================================================================================================/
# /=================================================================================================================================/


def start_booking(request):
    if request.method != "POST":
        # Only accept POST for starting a booking payment
        return redirect("userconfig:bookings", get_username=request.session.get("username"))

    pickup_city = request.POST.get("pickup_city", "")
    drop_city = request.POST.get("drop_city", "")
    pickup_date = request.POST.get("pickup_date", "")

    try:
        quantity = int(request.POST.get("quantity") or 0)
    except (ValueError, TypeError):
        quantity = 0

    try:
        weight = int(request.POST.get("weight") or 30)
    except (ValueError, TypeError):
        weight = 30

    try:
        fare = float(request.POST.get("fare") or 10.00)
    except (ValueError, TypeError):
        fare = 10.00

    # User Hidden Details
    user_name = request.POST.get("user_name", "")
    username = request.POST.get("username", "")
    user_email = request.POST.get("user_email", "")
    user_contact = request.POST.get("user_contact", "")

    params = {
        "user_name": user_name,
        "username": username,
        "user_email": user_email,
        "user_contact": user_contact,
        # =============================
        "pickup_city": pickup_city,
        "drop_city": drop_city,
        "pickup_date": pickup_date,
        "quantity": quantity,
        "weight": weight,
        "fare": fare,
    }

    if not all([user_name, username, user_email, user_contact]):
        messages.error(request, "All fields are required.")
        return redirect("userconfig:index")

    amount_in_paise = int(float(fare) * 100) if fare else 100

    # Initialize razorpay client
    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    callback_url = (
        f"http://127.0.0.1:8000/user/booking-success/?{urlencode(params)}"
    )

    # Sanitize contact: Razorpay requires contact length between 8 and 14 digits
    def sanitize_contact(raw_contact):
        if not raw_contact:
            return None
        digits = re.sub(r"\D", "", raw_contact)
        if 8 <= len(digits) <= 14:
            return digits
        return None

    sanitized_contact = sanitize_contact(user_contact)

    # Build customer and notify options depending on whether contact is valid
    customer = {"name": user_name, "email": user_email}
    if sanitized_contact:
        customer["contact"] = sanitized_contact

    notify_opts = {"email": True, "sms": bool(sanitized_contact)}

    try:
        payment_link = client.payment_link.create(
            {
                "amount": amount_in_paise,
                "currency": "INR",
                "description": f"Luggage Booking from {pickup_city} to {drop_city}",
                "customer": customer,
                # =================================================================
                "notify": notify_opts,
                "callback_url": callback_url,
                "callback_method": "get",
            }
        )
    except Exception as e:
        # Catch Razorpay client errors and show a friendly message
        messages.error(request, f"Payment provider error: {str(e)}")
        return redirect("userconfig:bookings", get_username=username)

    return redirect(payment_link["short_url"])


def luggage_booking_id():
    while True:
        first_two_digits = "22"
        remaining_digits = "".join(random.choices(string.digits, k=10))
        booking_id = first_two_digits + remaining_digits

        # ===============================================================================
        # Check whether respective 'Booking ID' exists in Model as Tracking ID
        if not BookingPaymentRecord.objects.filter(tracking_id=booking_id).exists():
            return booking_id


def booking_success(request):
    payment_id = request.GET.get("razorpay_payment_id", "")

    tracking_id = luggage_booking_id()

    # Get user info from session
    user_name = request.GET.get("user_name", "")
    username = request.GET.get("username", "")
    user_email = request.GET.get("user_email", "")
    user_contact = request.GET.get("user_contact", "")

    # Booking item
    pickup_city = request.GET.get("pickup_city", "")
    drop_city = request.GET.get("drop_city", "")
    pickup_date_raw = request.GET.get("pickup_date", "")
    quantity_raw = request.GET.get("quantity")
    weight_raw = request.GET.get("weight")
    fare_raw = request.GET.get("fare")

    # Normalize numeric fields
    try:
        quantity = int(quantity_raw) if quantity_raw is not None else None
    except (ValueError, TypeError):
        quantity = None

    try:
        weight = int(weight_raw) if weight_raw is not None else None
    except (ValueError, TypeError):
        weight = None

    try:
        fare = float(fare_raw) if fare_raw is not None else None
    except (ValueError, TypeError):
        fare = None

    # Parse pickup_date: prefer ISO YYYY-MM-DD, but accept common human-readable formats
    pickup_date = None
    if pickup_date_raw:
        # First try ISO
        from datetime import datetime

        tried = False
        try:
            pickup_date = datetime.strptime(pickup_date_raw, "%Y-%m-%d").date()
            tried = True
        except Exception:
            pass

        if not tried:
            # Try formats like 'Oct 16, 2025' or 'Oct. 16, 2025'
            for fmt in ("%b %d, %Y", "%b. %d, %Y", "%B %d, %Y"):
                try:
                    pickup_date = datetime.strptime(pickup_date_raw, fmt).date()
                    break
                except Exception:
                    continue

    BookingPaymentRecord.objects.create(
        payment_id=payment_id,
        tracking_id=tracking_id,
        user_name=user_name,
        username=username,
        user_email=user_email,
        user_contact=user_contact,
        # -----------------------------
        pickup_city=pickup_city,
        drop_city=drop_city,
        pickup_date=pickup_date,
        quantity=quantity,
        weight=weight,
        fare=fare,
    )

    # --- EMAIL DISABLED AS REQUESTED ---
    # subject = "(BKG)Payment Confirmation - Relokart"
    # body = (
    #     f"Dear {user_name}, \n\n"
    #     f"Thank you for your payment. Your transaction has been successfully processed.\n\n"
    #     f"Here are your details:\n\n"
    #     f"- Tracking ID: {tracking_id}\n\n"
    #     f"- Payment ID: {payment_id}\n\n"
    #     f"- Payment Status: Successful\n\n"
    #     f"You can use the Tracking ID to check the status of your booking at any time.\n\n"
    #     f"If you have any questions or need support, feel free to contact our team.\n\n"
    #     f"Best regards, \n"
    #     f"The Relokart Team."
    # )

    # # Send the success email
    # send_mail(
    #     subject,
    #     body,
    #     settings.EMAIL_HOST_USER,  # From email
    #     [user_email],  # To email
    #     fail_silently=False,
    # )
    # --- END EMAIL DISABLED ---

    messages.success(
        request,
        "Your payment was successful. "
        "A confirmation record has been created for tracking.",
    )

    return render(
        request,
        # Renders to a 'Payment Success' page only for booking requests
        "userconfig/booking/booking_success.html",
        {
            "payment_id": payment_id,
            "tracking_id": tracking_id,
            "user_name": user_name,
            "username": username,
            "user_email": user_email,
            "user_contact": user_contact,
            "pickup_city": pickup_city,
            "drop_city": drop_city,
            "pickup_date": pickup_date,
            "quantity": quantity,
            "weight": weight,
            "fare": fare,
        },
    )


# /=================================================================================================================================/
# /===== ROOM BOOKING SECTION (MODIFIED FOR DYNAMIC CALCULATION) ===================================================================/
# /=================================================================================================================================/


def start_room_booking(request):
    # Retrieve the temporary ID saved from the processing view in views.py
    room_booking_id = request.session.get("room_booking_id")

    # --- FIX 1: Handle missing session data (which causes the ValueError) ---
    if not room_booking_id:
        messages.error(request, "Booking session expired or incomplete. Please start over.")
        return redirect("userconfig:rooms")

    try:
        # Fetch data directly from the temporary database record (safe source)
        # This record contains the calculated TOTAL rent
        temp_record = RoomPaymentRecord.objects.get(id=room_booking_id)
        
        # Use the data from the temporary record to build payment link
        user_name = temp_record.user_name
        username = temp_record.username
        user_email = temp_record.user_email
        user_contact = temp_record.user_contact
        user_address = temp_record.user_address
        room_name = temp_record.room_name
        room_rent = temp_record.room_rent # This is the calculated TOTAL rent

    except RoomPaymentRecord.DoesNotExist:
        messages.error(request, "Invalid booking data found.")
        return redirect("userconfig:rooms")


    # --- RAZORPAY INITIATION LOGIC (Executed if session data is valid) ---
    
    room_rent_float = float(room_rent)

    # Ensure the amount is in paise and based on the server-calculated total
    amount_in_paise = int(room_rent_float * 100) if room_rent_float else 100

    # Sanitize contact: Razorpay requires contact length between 8 and 14 digits
    def sanitize_contact(raw_contact):
        if not raw_contact:
            return None
        digits = re.sub(r"\D", "", raw_contact)
        if 8 <= len(digits) <= 14:
            return digits
        return None

    sanitized_contact = sanitize_contact(user_contact)

    client = razorpay.Client(
         auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    params = {
         # Pass back data for success page creation
         "user_name": user_name,
         "username": username,
         "user_email": user_email,
         "user_contact": user_contact,
         "user_address": user_address,
         "room_name": room_name,
         "room_rent": room_rent,
    }

    callback_url = (
         f"http://127.0.0.1:8000/user/room-booking-success/?{urlencode(params)}"
    )

    customer = {"name": user_name, "email": user_email}
    if sanitized_contact:
        customer["contact"] = sanitized_contact

    notify_opts = {"email": True, "sms": bool(sanitized_contact)}

    payment_link = client.payment_link.create(
        {
            "amount": amount_in_paise,
            "currency": "INR",
            "description": room_name,
            "customer": customer,
            "notify": notify_opts,
            "callback_url": callback_url,
            "callback_method": "get",
        }
    )
    # This line ensures an HttpResponse is ALWAYS returned, fixing the ValueError
    return redirect(payment_link["short_url"]) 


# Generate random tracking IDs '44' series & '22' series
# ---------------------------------------------------------------------------------------------------------------------------/
def room_booking_id():
    while True:
        first_two_digits = "44"
        remaining_digits = "".join(random.choices(string.digits, k=10))
        room_booking_id = first_two_digits + remaining_digits
        if not RoomPaymentRecord.objects.filter(tracking_id=room_booking_id).exists():
            return room_booking_id


# Rooms Payment success page
# ----------------------------------------------------------------------------------------------------------------------------/
def room_booking_success(request):
    payment_id = request.GET.get("razorpay_payment_id", "")

    tracking_id = room_booking_id()

    # Get user info from parameters
    user_name = request.GET.get("user_name") 
    username = request.GET.get("username", "")
    user_email = request.GET.get("user_email") 
    user_contact = request.GET.get("user_contact") 
    user_address = request.GET.get("user_address", "") 

    # Booking item ie; Hostel or Product
    room_name = request.GET.get("room_name", "")
    room_rent = float(request.GET.get("room_rent", "") or 0.00)
    
    # Try to update the temporary RoomPaymentRecord (created when user started booking)
    temp_id = request.session.get("room_booking_id")
    if temp_id:
        try:
            temp = RoomPaymentRecord.objects.get(id=temp_id)
            temp.payment_id = payment_id
            temp.tracking_id = tracking_id
            temp.user_name = user_name
            temp.username = username
            temp.user_email = user_email
            temp.user_contact = user_contact
            temp.user_address = user_address
            temp.room_name = room_name
            temp.room_rent = room_rent
            temp.is_paid = True
            temp.save()
        except RoomPaymentRecord.DoesNotExist:
            # fallback to create a fresh record below
            temp = None
    else:
        temp = None

    if not temp:
        # If we couldn't update a temp record, create a new paid record including optional fields
        num_days = int(request.GET.get("num_days", 1) or 1)
        num_rooms = int(request.GET.get("num_rooms", 1) or 1)
        RoomPaymentRecord.objects.create(
            payment_id=payment_id,
            tracking_id=tracking_id,
            user_name=user_name,
            username=username,
            user_email=user_email,
            user_contact=user_contact,
            user_address=user_address,
            # -----------------------------
            room_name=room_name,
            room_rent=room_rent,
            num_days=num_days,
            num_rooms=num_rooms,
            is_paid=True,
        )

    # --- EMAIL DISABLED AS REQUESTED ---
    # subject = "(ACM)Payment Confirmation - Relokart"
    # body = (
    #     f"Dear {user_name}, \n\n"
    #     f"Thank you for your payment. Your transaction has been successfully processed.\n\n"
    #     f"Here are your details:\n\n"
    #     f"- Tracking ID: {tracking_id}\n\n"
    #     f"- Payment ID: {payment_id}\n\n"
    #     f"- Payment Status: Successful\n\n"
    #     f"You can use the Tracking ID to check the status of your booking at any time.\n\n"
    #     f"If you have any questions or need support, feel free to contact our team.\n\n"
    #     f"Best regards, \n"
    #     f"The Relokart Team."
    # )

    # # Send the success email
    # send_mail(
    #     subject,
    #     body,
    #     settings.EMAIL_HOST_USER,  # From email
    #     [user_email],  # To email
    #     fail_silently=False,
    # )
    # --- END EMAIL DISABLED ---

    messages.success(
        request,
        "Your payment was successful. "
        "A confirmation record has been created for tracking.",
    )

    return render(
        request,
        "userconfig/rooms/room_booking_success.html",
        {
            "payment_id": payment_id,
            "tracking_id": tracking_id,
            "user_name": user_name,
            "username": username,
            "user_email": user_email,
            "user_contact": user_contact,
            # ----------------------------------
            "user_address": user_address,
            "room_name": room_name,
            "room_rent": room_rent,
        },
    )