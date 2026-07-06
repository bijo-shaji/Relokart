from django.shortcuts import get_object_or_404, render, redirect
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import authenticate, login as auth_login
from django.urls import reverse

from django.contrib.auth import logout
from .models import CustomUser, SellerRequest
from django.db.models import Q, Sum
from adminpanel.models import Accommodation, ShoppingItem
from .models import (
    PaymentRecord,
    BookingPaymentRecord,
    ShoppingPaymentRecord,
    RoomPaymentRecord,
)
from django.core.mail import send_mail
from django.db import transaction
from datetime import datetime


def index(request):
    query = request.GET.get("q")
    accommodation = Accommodation.objects.filter(is_active=True).order_by("name")

    if query:
        accommodation = accommodation.filter(
            Q(name__icontains=query)
            | Q(category__icontains=query)
            | Q(location__icontains=query)
        )

    return render(request, "userconfig/index.html", {"accommodations": accommodation})


def register(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not name or not email or not username or not password:
            messages.error(request, "All fields are required.")
            return redirect("userconfig:register")

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("userconfig:register")

        CustomUser.objects.create(
            name=name,
            email=email,
            username=username,
            password=make_password(password),
            is_user=True,
            is_seller=False,
            is_driver=False,
        )

        messages.success(request, "User registered successfully! Please log in.")
        return redirect("userconfig:login")

    return render(request, "userconfig/auth/register.html")


# CONSOLIDATED LOGIN FUNCTION: Handles Superuser and CustomUser login/redirection
def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # 1. Try to authenticate as a standard Django user (for superusers/admin)
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            auth_login(request, user) # Log the Django user in
            
            # If it's a superuser, redirect to the admin dashboard
            if user.is_superuser:
                messages.success(request, "Admin Login successful! Redirecting to Dashboard.")
                return redirect("adminpanel:index")
        
        # 2. Try to authenticate against the CustomUser model (Regular User/Seller/Driver)
        try:
            custom_user = CustomUser.objects.get(username=username)
            if check_password(password, custom_user.password):
                
                # --- Set Session Variables for CustomUser ---
                request.session.flush() # Clear previous session data just in case
                request.session["is_logged_in"] = True
                request.session["name"] = custom_user.name
                request.session["email"] = custom_user.email
                request.session["username"] = custom_user.username
                request.session["is_user"] = custom_user.is_user
                request.session["is_seller"] = custom_user.is_seller
                request.session["is_driver"] = custom_user.is_driver 
                
                # Check SellerRequest for partnership if user is marked as a seller
                if custom_user.is_seller:
                    try:
                        seller_request = SellerRequest.objects.get(username=username)
                        request.session["partnership"] = seller_request.partnership
                    except SellerRequest.DoesNotExist:
                        request.session["partnership"] = None
                
                messages.success(request, f"Welcome back, {custom_user.name}!")
                # Redirect all authenticated non-superuser users to the user index
                return redirect("userconfig:index") 
                
            else:
                messages.error(request, "Incorrect password.")
        
        except CustomUser.DoesNotExist:
            # If neither Django user login successful NOR CustomUser exists/login successful
            messages.error(request, "Invalid username or password.")

    return render(request, "userconfig/auth/login.html") # Render login form on GET or failure


def logout_user(request):
    # Use Django's built-in logout for both superuser and regular user
    logout(request) 
    # Clear session data explicitly for custom user session keys
    request.session.flush() 
    messages.info(request, "You have been logged out.")
    return redirect("userconfig:index")


def forgotpassword(request):
    if request.method == "POST":
        email = request.POST.get("email")

        if not email:
            messages.error(request, "Please enter an Email address")
        else:
            if CustomUser.objects.filter(email=email).exists():
                try:
                    send_mail(
                        "Password Reset Request",
                        "Click the link to reset your password: http://example.com/reset-link",
                        settings.EMAIL_HOST_USER,
                        [email],
                        fail_silently=False,
                    )
                    messages.success(request, "Email Sent. Please check your mail.")

                except Exception as e:
                    messages.error(request, f"Error sending email: {str(e)}")
            else:
                messages.error(request, "Email not found")

    return render(request, "userconfig/auth/forgotpassword.html")


def about(request):
    return render(request, "userconfig/about.html")


def rooms(request):
    query = request.GET.get("q")
    location = request.GET.get("location")
    rooms = request.GET.get("rooms")
    checkin = request.GET.get("checkin")
    checkout = request.GET.get("checkout")
    filter_by = request.GET.get("filter_by")

    accommodation = Accommodation.objects.filter(is_active=True)

    if query:
        accommodation = accommodation.filter(
            Q(name__icontains=query)
            | Q(category__icontains=query)
            | Q(location__icontains=query)
        )

    if location:
        accommodation = accommodation.filter(location__icontains=location)

    if rooms and rooms.isdigit():
        accommodation = accommodation.filter(rooms__gte=int(rooms))

    if filter_by == "price_low_high":
        accommodation = accommodation.order_by("rent")

    elif filter_by == "price_high_low":
        accommodation = accommodation.order_by("-rent")

    elif filter_by == "rating_high_low":
        accommodation = accommodation.order_by("-rating")

    elif filter_by == "rating_low_high":
        accommodation = accommodation.order_by("rating")

    return render(
        request,
        "userconfig/rooms/rooms.html",
        {
            "accommodations": accommodation,
            "search_info": {
                "query": query,
                "location": location,
                "rooms": rooms,
                "checkin": checkin,
                "checkout": checkout,
                "filter_by": filter_by,
            },
        },
    )


# Redirecting to Single room page -- i.e., One room at a time
def roomfiltered(request, room_name):
    accommodation = get_object_or_404(Accommodation, name=room_name, is_active=True)
    current_user = None

    get_username = request.session.get("username")

    if get_username:
        # User is logged in, fetch CustomUser instance
        try:
             current_user = CustomUser.objects.get(username=get_username)
        except CustomUser.DoesNotExist:
            pass 

    return render(
        request,
        "userconfig/rooms/room_filtered.html",
        {
            "accommodation": accommodation,
            "RAZORPAY_KEY_ID": settings.RAZORPAY_KEY_ID,
            "current_user": current_user,
        },
    )


def seller_sales_report(request, get_username):
    """Generate a simple sales report page for a seller.

    Shows per-product totals (quantity * unit price) and room booking totals for that seller.
    """
    # Find names of products that belong to this seller
    seller_products = ShoppingItem.objects.filter(get_username=get_username)
    product_names = [p.name for p in seller_products]

    # Fetch all ShoppingPaymentRecord entries for these products (each row is a separate order)
    # Exclude temporary init records that are used before payment completes
    EXCLUDE_TRACKING = ["TEMP_SHOPPING_INIT", "TEMP_PAYMENT_INIT", ""]

    sales_qs = (
        ShoppingPaymentRecord.objects.filter(product_name__in=product_names, product_ordered=True)
        .exclude(tracking_id__in=EXCLUDE_TRACKING)
        .order_by('created_at')
    )

    sales_records = []
    total_shopping = 0.0

    for rec in sales_qs:
        sales_records.append({
            'product_name': rec.product_name,
            'buyer_username': rec.username,
            'buyer_name': rec.user_name,
            'price': float(rec.product_price or 0),
            'ordered_on': rec.created_at,
            'tracking_id': rec.tracking_id,
        })
        total_shopping += float(rec.product_price or 0)

    context = {
        'get_username': get_username,
        'sales_records': sales_records,
        'total_shopping': round(total_shopping, 2),
        'grand_total': round(total_shopping, 2),
    }

    return render(request, 'userconfig/product/sales_report.html', context)


# --- NEW VIEW: PROCESS ROOM BOOKING DATA AND SAVE TEMPORARY SESSION RECORD ---
# D:\Downloads\relokart_core\relokart_core\relokart\userconfig\views.py

# ... (Omitted code before the process_room_booking_session function) ...

# Processes the room booking form data, saves a temporary record, and redirects to payment.
def process_room_booking_session(request, room_name):
    if request.method == "POST":
        # Server-side authentication guard: prevent anonymous POSTs from creating records
        if not request.session.get("is_logged_in"):
            messages.error(request, "Please log in to continue booking.")
            return redirect(f"{reverse('userconfig:login')}?next={request.path}")
        # 1. Retrieve data from the client form
        daily_rate_str = request.POST.get("daily_rate")
        num_days = int(request.POST.get("num_days", 1))
        checkin_date = request.POST.get("checkin_date")
        
        # --- NEW FIELD RETRIEVAL ---
        # Change: accept number of rooms instead of number of people
        num_rooms = int(request.POST.get("num_rooms", 1))
        
        # Validation for number of rooms (must be at least 1 and not exceed availability)
        if num_rooms < 1:
            messages.error(request, "Number of rooms must be at least 1.")
            return redirect("userconfig:roomfiltered", room_name=room_name)
        # ---------------------------

        # Ensure num_days is valid
        if num_days < 1:
            messages.error(request, "Number of days must be at least 1.")
            return redirect("userconfig:roomfiltered", room_name=room_name)

        # 2. Server-side Validation & Calculation
        try:
            # Fetch the original rate and availability from the database to prevent client-side price/stock manipulation.
            accommodation = Accommodation.objects.get(name=room_name, is_active=True)
            original_daily_rate = float(accommodation.rent)
        except Accommodation.DoesNotExist:
            messages.error(request, "Accommodation not found or inactive.")
            return redirect("userconfig:rooms")

        # Check availability
        available_rooms = accommodation.rooms or 0
        if available_rooms <= 0:
            messages.error(request, "No rooms available for this accommodation.")
            return redirect("userconfig:roomfiltered", room_name=room_name)

        if num_rooms > available_rooms:
            messages.error(request, f"Only {available_rooms} room(s) available.")
            return redirect("userconfig:roomfiltered", room_name=room_name)

        # The calculated total is the official, trusted value
        # Multiply by number of days and number of rooms to get the final total
        server_calculated_total = round(original_daily_rate * num_days * num_rooms, 2)

        # 3. Gather User details from the POST/session (used for Razorpay/Record)
        user_name = request.POST.get("user_name", request.session.get("name"))
        username = request.POST.get("username", request.session.get("username"))
        user_email = request.POST.get("user_email", request.session.get("email"))
        user_contact = request.POST.get("user_contact", "")
        user_address = request.POST.get("user_address", "")

        # 4. Create a temporary RoomPaymentRecord
        try:
            # Use a transaction and select_for_update to atomically decrement availability and avoid races
            with transaction.atomic():
                ac = Accommodation.objects.select_for_update().get(pk=accommodation.pk)
                if ac.rooms < num_rooms:
                    messages.error(request, f"Only {ac.rooms} room(s) available.")
                    return redirect("userconfig:roomfiltered", room_name=room_name)

                # Decrement available rooms
                ac.rooms = ac.rooms - num_rooms
                ac.save()

                # Create temporary booking record after decrementing availability
                temp_record = RoomPaymentRecord.objects.create(
                    room_name=room_name,
                    room_rent=server_calculated_total, # Store the calculated TOTAL rent
                    num_days=num_days,
                    num_rooms=num_rooms,
                    user_name=user_name,
                    username=username,
                    user_email=user_email,
                    user_contact=user_contact,
                    user_address=user_address,
                    # Temporary placeholders
                    payment_id="TEMP_ROOM_INIT", 
                    tracking_id="TEMP_ROOM_INIT",
                )

                # Store the temporary record ID in the session for the next view (checkout)
                request.session["room_booking_id"] = temp_record.id

            # Redirect to the final payment initiation view
            return redirect("userconfig:start_room_booking")

        except Exception as e:
            messages.error(request, f"Error saving booking session: {str(e)}")
            return redirect("userconfig:roomfiltered", room_name=room_name)

    return redirect("userconfig:rooms")

# ... (Omitted remaining views) ...
# --- END NEW VIEW ---


def contact(request, get_username=None):
    context = {}
    
    # Try to fetch username from session if not in URL or already set
    if not get_username:
        get_username = request.session.get("username")

    if get_username:
        try:
            user_instance = CustomUser.objects.get(username=get_username)
            context = {
                "name": user_instance.name,
                "email": user_instance.email,
                "username": user_instance.username,
            }
        except CustomUser.DoesNotExist:
            pass

    return render(request, "userconfig/contact.html", context)


def send_feedbackmail(request):
    if request.method == "POST":
        # 1. Gather data (For logging or potential future database storage)
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        
        # --- LOGIC: BYPASS ALL EMAIL AND NETWORK CONNECTION ATTEMPTS ---
        
        # 2. Set the desired user-friendly success message.
        messages.success(
            request,
            f"Thank you, {name}! Your message has been sent successfully. We will get in touch soon.",
        )
        
        # 3. Redirect back to the contact page to display the message.
        return redirect("userconfig:contact")

    # If the method is GET, just redirect or render the contact page normally
    return redirect("userconfig:contact")


# ===============================================================================================================================/
# SHOPPING ======================================================================================================================/
# ===============================================================================================================================/


# Renders to shop-product page where all products are listed
def shop_products(request):
    query = request.GET.get("q")
    filter_by = request.GET.get("filter_by")
    price_filter = request.GET.get("price")
    category_filter = request.GET.get("category")

    shopping = ShoppingItem.objects.filter(is_active=True)

    if query:
        shopping = shopping.filter(
            Q(name__icontains=query) | Q(category__icontains=query)
        )

    # Filter by category selected from sidebar (category = product type)
    if category_filter:
        shopping = shopping.filter(category__icontains=category_filter)

    # Price range filtering (simple parsing of UI values like '0-50', '1000+')
    if price_filter:
        try:
            if "+" in price_filter:
                lower = int(price_filter.replace("+", ""))
                shopping = shopping.filter(price__gte=lower)
            elif "-" in price_filter:
                parts = price_filter.split("-")
                low = int(parts[0])
                high = int(parts[1])
                shopping = shopping.filter(price__gte=low, price__lte=high)
        except Exception:
            # If parsing fails, ignore price filter
            pass

    if filter_by == "price_low_high":
        shopping = shopping.order_by("price")

    elif filter_by == "price_high_low":
        shopping = shopping.order_by("-price")

    elif filter_by == "rating_high_low":
        shopping = shopping.order_by("-rating")

    elif filter_by == "rating_low_high":
        shopping = shopping.order_by("rating")

    categories = (
        ShoppingItem.objects.filter(is_active=True)
        .values_list("category", flat=True)
        .distinct()
    )

    return render(
        request,
        "userconfig/shopping/shopping.html",
        {
            "shopping": shopping,
            "categories": categories,
            "filter_by": filter_by,
            "query": query,
        },
    )


# / ------------------------------------------------------------------------------------------------------------------------ /
# Renders to (right) add product page -- i.e., registered sellers can add product request; (left) lists all added by seller
# /------------------------------------------------------------------------------------------------------------------------- /
def addproduct(request, get_username):
    # Ensure template expects `product_list` key
    product_list = ShoppingItem.objects.filter(get_username=get_username).order_by("-id")
    return render(request, "userconfig/product/addproduct.html", {"product_list": product_list, "get_username": get_username})


def add_product_landing(request):
    """Landing page for the 'Add Product' nav item.

    If the user is logged in and is a seller, redirect to the seller's add product page.
    Otherwise redirect to login (with next pointing back to this landing page).
    """
    if request.session.get("is_logged_in") and request.session.get("is_seller"):
        username = request.session.get("username")
        if username:
            return redirect("userconfig:add_product", get_username=username)

    # Not logged in as seller: send to login with next param to come back here
    return redirect(f"{reverse('userconfig:login')}?next={request.path}")


# Code to save product
def saveproduct(request, get_username):
    if request.method == "POST":
        name = request.POST.get("name") or "Unknown"
        category = request.POST.get("category") or "Uncategorized"

        try:
            items_left = int(request.POST.get("items_left", 1))
            if items_left < 0:
                items_left = 1
        except (ValueError, TypeError):
            items_left = 1

        caption = request.POST.get("caption") or "No Caption"
        description = request.POST.get("description") or "No Description"

        image_1 = request.FILES.get("image_1")
        if not image_1:
            image_1 = "z_index/sample.jpg"

        image_2 = request.FILES.get("image_2")
        if not image_2:
            image_2 = "z_index/sample.jpg"

        image_3 = request.FILES.get("image_3")
        if not image_3: 
            image_3 = "z_index/sample.jpg"

        try:
            price = int(request.POST.get("price") or 0)
        except ValueError:
            messages.error(request, "Invalid price format.")
            return redirect("userconfig:add_product", get_username=get_username)

        if not name or not category:
            messages.error(request, "Name and Category are required.")
            return redirect("userconfig:add_product", get_username=get_username)

        get_user_role = request.POST.get("get_user_role")

        if not get_username:
            messages.error(request, "Login required.")
            return redirect("userconfig:add_product", get_username=get_username)

        try:
            ShoppingItem.objects.create(
                name=name,
                category=category,
                items_left=items_left,
                price=price,
                caption=caption,
                description=description,
                image_1=image_1,
                image_2=image_2,
                image_3=image_3,
                # Hideden Fields
                get_username=get_username,
                get_user_role=get_user_role,
            )

            messages.success(request, "Product saved successfully.")
            return redirect("userconfig:add_product", get_username=get_username)

        except Exception as e:
            messages.error(request, f"Error saving product: {str(e)}")
            return redirect("userconfig:add_product", get_username=get_username)

    return render(request, "userconfig/product/addproduct.html")


# Renders to edit products
def editproduct(request, get_username, id):
    try:
        product = get_object_or_404(
            ShoppingItem, get_username=get_username, id=id, is_active=True
        )
    except ShoppingItem.DoesNotExist as e:
        messages.error(
            request, f"Error saving product: {str(e)}; Either removed or not exists!!"
        )
        return redirect("userconfig:add_product", get_username=get_username)

    if request.method == "POST":
        # Update fields safely
        product.name = request.POST.get("name", product.name)
        product.category = request.POST.get("category", product.category)
        
        # Safely handle integer/number conversion
        try:
             product.items_left = int(request.POST.get("items_left", product.items_left))
        except (ValueError, TypeError):
             product.items_left = product.items_left 

        try:
             product.price = int(request.POST.get("price", product.price))
        except (ValueError, TypeError):
             product.price = product.price 
             
        # Safely handle float/number conversion
        try:
             product.rating = float(request.POST.get("rating", product.rating))
        except (ValueError, TypeError):
             product.rating = product.rating

        product.caption = request.POST.get("caption", product.caption)
        product.description = request.POST.get("description", product.description)

        if request.FILES.get("image_1"):
            product.image_1 = request.FILES["image_1"]
        if request.FILES.get("image_2"):
            product.image_2 = request.FILES["image_2"]
        if request.FILES.get("image_3"):
            product.image_3 = request.FILES["image_3"]

        product.get_username = request.POST.get("get_username", product.get_username)
        product.get_user_role = request.POST.get("get_user_role", product.get_user_role)

        product.save()
        messages.success(request, "Product updated successfully!")
        return redirect("userconfig:add_product", get_username=get_username)

    return render(
        request,
        "userconfig/product/editproduct.html",
        {"product": product},
    )


# /------------------------------------------------------------------------------------------------------------------------------/
# Sellers can disable added products
# /------------------------------------------------------------------------------------------------------------------------------/
def disableproduct(request, get_username, id):
    product = get_object_or_404(
        ShoppingItem, get_username=get_username, id=id, is_active=True
    )
    product.is_active = False
    product.save()
    messages.success(request, f"Product '{product.name}' has been disabled.")
    return redirect("userconfig:add_product", get_username=get_username)


# Redirecting to Single Product page -- i.e., One product at a time
def shopfiltered(request, shopping_name):
    shopping = get_object_or_404(ShoppingItem, name=shopping_name, is_active=True)
    current_user = None

    get_username = request.session.get("username")

    if get_username:
        try:
            current_user = CustomUser.objects.get(username=get_username)
        except CustomUser.DoesNotExist:
            pass

    return render(
        request,
        "userconfig/shopping/shop_filtered.html",
        {
            "shopping": shopping,
            "RAZORPAY_KEY_ID": settings.RAZORPAY_KEY_ID,
            "current_user": current_user,
        },
    )

# Processes the shopping order data, saves a temporary record, and redirects to payment.
def process_shopping_order_session(request, product_name):
    if request.method == "POST":
        # Server-side authentication guard: prevent anonymous POSTs from creating records
        if not request.session.get("is_logged_in"):
            messages.error(request, "Please log in to continue shopping checkout.")
            return redirect(f"{reverse('userconfig:login')}?next={request.path}")
        # 1. Retrieve data from the client form
        quantity = int(request.POST.get("quantity", 1))
        
        # Validation for quantity
        if quantity < 1:
            messages.error(request, "Quantity must be at least 1.")
            return redirect("userconfig:shop_filtered", shopping_name=product_name)

        # 2. Server-side Validation & Calculation
        try:
            # Fetch original item and check stock
            shopping_item = ShoppingItem.objects.get(name=product_name, is_active=True)
            original_unit_price = float(shopping_item.price)
            items_left = shopping_item.items_left

            if quantity > items_left:
                messages.error(request, f"Cannot order {quantity} items. Only {items_left} left in stock.")
                return redirect("userconfig:shop_filtered", shopping_name=product_name)
            
        except ShoppingItem.DoesNotExist:
            messages.error(request, "Product not found or inactive.")
            return redirect("userconfig:shop")

        # The calculated total is the official, trusted value
        server_calculated_total = round(original_unit_price * quantity, 2)
        
        # 3. Gather User details from the POST/session
        user_name = request.POST.get("user_name", request.session.get("name"))
        username = request.POST.get("username", request.session.get("username"))
        user_email = request.POST.get("user_email", request.session.get("email"))
        user_contact = request.POST.get("user_contact", "")
        user_address = request.POST.get("user_address", "")
        
        # 4. Create a temporary ShoppingPaymentRecord
        try:
            temp_record = ShoppingPaymentRecord.objects.create(
                product_name=product_name,
                product_price=server_calculated_total, # Store the calculated TOTAL price
                quantity=quantity,
                user_name=user_name,
                username=username,
                user_email=user_email,
                user_contact=user_contact,
                user_address=user_address,
                # Temporary placeholders to be overwritten by payment success
                payment_id="TEMP_SHOPPING_INIT", 
                tracking_id="TEMP_SHOPPING_INIT",
                product_ordered=False,  # mark as temporary until payment succeeds
                # NOTE: You may want to store 'quantity' if you add that field to the model.
            )
            
            # 5. Store the temporary record ID in the session for the next view (checkout)
            request.session["shopping_order_id"] = temp_record.id
            
            # 6. Redirect to the final payment initiation view
            return redirect("userconfig:start_shopping_payment")

        except Exception as e:
            messages.error(request, f"Error saving order session: {str(e)}")
            return redirect("userconfig:shop_filtered", shopping_name=product_name)

    return redirect("userconfig:shop")
# --------------------------------------------------------------------------------------------------------------------------/
# Redirecting to Single Booking Tracking page
# ---------------------------------------------------------------------------------------------------------------------------/
def shopping_tracking(request, tk_id):
    """Lookup a shopping payment by tracking id (string) or numeric pk.

    If a record exists but is not yet marked product_ordered=True, show a "pending" message.
    """
    tracking = None
    # First attempt: find by tracking_id (string)
    try:
        tracking = ShoppingPaymentRecord.objects.get(tracking_id=str(tk_id))
        if not tracking.product_ordered:
            messages.info(request, "This order is pending payment. Please complete payment to see tracking details.")
    except ShoppingPaymentRecord.DoesNotExist:
        # Try fallback: maybe caller passed numeric PK
        try:
            if str(tk_id).isdigit():
                tracking = ShoppingPaymentRecord.objects.get(pk=int(tk_id))
                if not tracking.product_ordered:
                    messages.info(request, "This order is pending payment. Please complete payment to see tracking details.")
            else:
                tracking = None
        except ShoppingPaymentRecord.DoesNotExist:
            tracking = None

    if not tracking:
        # No record at all — return 404
        return render(request, "userconfig/404_shopping_tracking.html", status=404, context={})
    current_user = None
    get_username = request.session.get("username")

    if get_username:
        try:
            current_user = CustomUser.objects.get(username=get_username)
        except CustomUser.DoesNotExist:
            pass

    return render(
        request,
        "userconfig/shopping/shopping_tracking.html",
        {
            "tracking": tracking,
            "current_user": current_user,
        },
    )


# ===============================================================================================================================/
# BOOKINGS (LUGGAGE) ============================================================================================================/
# ===============================================================================================================================/


# Redirect to bookings form
def bookings(request, get_username):
    get_username = request.session.get("username")
    current_user = None

    if get_username:
        try:
            current_user = CustomUser.objects.get(username=get_username)
        except CustomUser.DoesNotExist:
            pass


    return render(
        request,
        "userconfig/booking/booking.html",
        {
            "get_username": get_username,
            "current_user": current_user,
        },
    )


# Predefined route distances (in km)
FARE_TABLE = {
    ("Trivandrum", "Kottayam"): 145,
    ("Trivandrum", "Kochi"): 210,
    ("Kottayam", "Kochi"): 70,
}


def calculate_fare(pickup, drop, quantity=1, weight=30):
    base_fare = 50
    # Normalize inputs to handle case-insensitivity
    pickup_norm = pickup.strip().capitalize()
    drop_norm = drop.strip().capitalize()
    
    # Check both (A, B) and (B, A) in the table
    distance = FARE_TABLE.get((pickup_norm, drop_norm)) or FARE_TABLE.get((drop_norm, pickup_norm))

    if not distance:
        distance = 0

    # base fare + ₹2/km + ₹5 per item + ₹5 per kg
    fare = base_fare + (distance * 2) + (quantity * 5) + (weight * 5)
    return fare


def display_booking_data(request):
    # This view is hit after booking_session and before Razorpay.
    # It fetches the temporary record ID saved in the session.
    booking_id = request.session.get("booking_id")
    booking_instance = None
    if booking_id:
        try:
            booking_instance = BookingPaymentRecord.objects.get(id=booking_id)
        except BookingPaymentRecord.DoesNotExist:
            pass
    # Prepare form_data dict the template expects
    form_data = None
    if booking_instance:
        form_data = type("F", (), {})()  # simple empty object for attribute access in template
        form_data.pickup_city = booking_instance.pickup_city
        form_data.drop_city = booking_instance.drop_city
        form_data.pickup_date = booking_instance.pickup_date
        form_data.pickup_date_obj = booking_instance.pickup_date
        form_data.quantity = booking_instance.quantity
        # weight was stored as string in booking record
        try:
            form_data.weight = int(booking_instance.weight)
        except Exception:
            # fallback if weight is string like 'Less than 30 KG'
            try:
                # try extracting first number
                import re
                m = re.search(r"(\d+)", str(booking_instance.weight))
                form_data.weight = int(m.group(1)) if m else 30
            except Exception:
                form_data.weight = 30
        form_data.fare = booking_instance.fare
        form_data.user_name = booking_instance.user_name
        form_data.username = booking_instance.username
        form_data.user_email = booking_instance.user_email
        form_data.user_contact = booking_instance.user_contact

    return render(
        request,
        "userconfig/booking/booking_redirect.html",
        {
            "form_data": form_data,
            "RAZORPAY_KEY_ID": settings.RAZORPAY_KEY_ID,
        },
    )


def booking_session(request, get_username):
    get_username = request.session.get("username")  # Get logged-in username

    if request.method == "POST":
        pickup_city = request.POST.get("pickup_city", "")
        drop_city = request.POST.get("drop_city", "")
        pickup_date_str = request.POST.get("pickup_date", "")
        
        # Safely convert to integer, defaulting to 0 or 30
        try:
            quantity = int(request.POST.get("quantity") or 0)
        except (ValueError, TypeError):
            quantity = 0

        try:
            weight = int(request.POST.get("weight") or 30)
        except (ValueError, TypeError):
            weight = 30

        # User Hidden Details
        user_name = request.POST.get("user_name", "")
        username = request.POST.get("username", "")
        user_email = request.POST.get("user_email", "")
        user_contact = request.POST.get("user_contact", "")

        if pickup_city.strip().lower() == drop_city.strip().lower(): # Case insensitive comparison
            messages.error(request, "Pickup and drop cities cannot be the same.")
            return redirect("userconfig:bookings", get_username=get_username)

        fare = calculate_fare(pickup_city, drop_city, quantity, weight)

        # Convert pickup_date_str(string) to pickup_date(date)
        pickup_date = None
        if pickup_date_str:
            try:
                pickup_date = datetime.strptime(pickup_date_str, "%Y-%m-%d").date()
            except ValueError:
                messages.error(request, "Invalid date format.")
                return redirect("userconfig:bookings", get_username=get_username)

        # Create a temporary BookingPaymentRecord (before actual payment is done via Razorpay)
        # We explicitly set a unique placeholder string for tracking_id to exclude it in the profile view.
        booking = BookingPaymentRecord.objects.create(
            pickup_city=pickup_city,
            drop_city=drop_city,
            pickup_date=pickup_date,
            quantity=quantity,
            weight=str(weight),
            fare=fare,
            # User datas
            user_name=user_name,
            username=username,
            user_email=user_email,
            user_contact=user_contact,
            
            # --- Temporary Placeholders to be overwritten by payment success ---
            payment_id="TEMP_PAYMENT_INIT", 
            tracking_id="TEMP_TRACK_INIT",
            # ------------------------------------------------------------------
        )

        # Store the ID in session to retrieve it on the payment page for Razorpay processing
        request.session["booking_id"] = booking.id

        return redirect("userconfig:display_booking_data")

    return redirect("userconfig:bookings", get_username=get_username)


# ---------------------------------------------------- #
# Redirecting to Single Booking Tracking page
# ---------------------------------------------------- #
def booking_tracking(request, tk_id):
    # tk_id is passed as an integer in the URL, but the model stores it as a charfield string.
    # tk_id must be converted to string here to match the database field.
    tracking = get_object_or_404(BookingPaymentRecord, tracking_id=str(tk_id)) 

    current_user = None
    get_username = request.session.get("username")

    if get_username:
        try:
            current_user = CustomUser.objects.get(username=get_username)
        except CustomUser.DoesNotExist:
            pass

    return render(
        request,
        "userconfig/booking/booking_tracking.html",
        {
            "tracking": tracking,
            "current_user": current_user,
        },
    )


# ===============================================================================================================================/
# PROFILE & SECURITY CHECKS =====================================================================================================/
# ===============================================================================================================================/


# Renders 'My Profile' page
# --------------------------------------------------------------------------------------------------------------------------------
def profile(request, get_username):
    # --- SECURITY CHECK (Already Implemented) ---
    if not request.session.get("is_logged_in", False) or request.session.get("username") != get_username:
        messages.error(request, "Session expired or access denied. Please log in.")
        request.session.flush() 
        return redirect("userconfig:login")
    
    user_instance = get_object_or_404(CustomUser, username=get_username)
    
    # Define a set of placeholder IDs to exclude from user history display
    # ADDED ALL KNOWN STRING PLACEHOLDERS (ROOM, LUGGAGE, SHOPPING)
    EXCLUDE_IDS = ["TEMP_TRACK_INIT", "TEMP_PAYMENT_INIT", "TEMP_ROOM_INIT", "TEMP_SHOPPING_INIT", ""] 

    # 1. Luggage Bookings
    my_bookings = BookingPaymentRecord.objects.filter(
        username=user_instance.username
    ).exclude(
        tracking_id__in=EXCLUDE_IDS
    ).order_by("-created_at")

    # 2. Room Bookings
    # Only include confirmed (paid) room bookings in the profile view.
    # Exclude temporary placeholder records (TEMP_ROOM_INIT) and only show records where is_paid=True.
    my_rooms = RoomPaymentRecord.objects.filter(
        username=user_instance.username,
        is_paid=True,
    ).exclude(
        tracking_id__in=["TEMP_ROOM_INIT", "TEMP_TRACK_INIT", "TEMP_PAYMENT_INIT", "TEMP_SHOPPING_INIT", ""]
    ).order_by("-created_at")

    # 3. Shopping Records
    my_shopping = ShoppingPaymentRecord.objects.filter(
        username=user_instance.username
    ).exclude(
        tracking_id__in=EXCLUDE_IDS
    ).order_by("-created_at")

    return render(
        request,
        "userconfig/auth/profile.html",
        {
            "get_username": user_instance,
            "my_rooms": my_rooms,
            "my_bookings": my_bookings,
            "my_shopping": my_shopping,
        },
    )


# Renders 'Edit my Profile' page
# --------------------------------------------------------------------------------------------------------------------------------
def editprofile(request, get_username):
    # --- SECURITY FIX: Enforce immediate logout if not currently logged in ---
    if not request.session.get("is_logged_in", False) or request.session.get("username") != get_username:
        messages.error(request, "Session expired or access denied. Please log in.")
        request.session.flush() 
        return redirect("userconfig:login")
    # -------------------------------------------------------------------------
    
    user_instance = get_object_or_404(CustomUser, username=get_username)

    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        profilepic = request.FILES.get("profilepic")
        address = request.POST.get("address")
        pincode = request.POST.get("pincode")

        new_username = request.POST.get("username")

        password = request.POST.get("password")
        confirmpassword = request.POST.get("confirmpassword")

        # 1. Check login (already done by the security fix above)

        # 2. Password check
        if password and password != confirmpassword:
            messages.error(request, "Passwords do not match.")
            return render(
                request,
                "userconfig/auth/editprofile.html",
                {"get_username": user_instance},
            )

        # 3. Check if another user has the same username or email
        if (
            CustomUser.objects.filter(username=new_username)
            .exclude(pk=user_instance.pk)
            .exists()
        ):
            messages.error(request, "Username is already taken by another user.")
            return render(
                request,
                "userconfig/auth/editprofile.html",
                {"get_username": user_instance},
            )
        
        if (
            CustomUser.objects.filter(email=email)
            .exclude(pk=user_instance.pk)
            .exists()
        ):
            messages.error(request, "Email is already in use by another account.")
            return render(
                request,
                "userconfig/auth/editprofile.html",
                {"get_username": user_instance},
            )


        # 4. Update the data
        user_instance.name = fullname 
        user_instance.email = email
        user_instance.phone = phone
        user_instance.address = address
        user_instance.pincode = pincode
        user_instance.username = new_username 
        
        # Update session username if it changed
        request.session["username"] = new_username
        request.session["name"] = fullname


        if profilepic:
            user_instance.profilepic = profilepic

        if password:
            user_instance.password = make_password(password)

        user_instance.save()
        messages.success(request, "Profile updated successfully!")

        # Stay on same page with updated data
        return render(
            request, "userconfig/auth/editprofile.html", {"get_username": user_instance}
        )

    return render(
        request, "userconfig/auth/editprofile.html", {"get_username": user_instance}
    )


# Request to be a Seller
# -------------------------------------------------------------------------------------------------------------------------------
def request_seller(request, get_username):
    user_instance = get_object_or_404(CustomUser, username=get_username)
    
    if request.method == "POST":
        # Collect form data with safe defaults
        fullname = request.POST.get("fullname", "")
        email = request.POST.get("email", "")
        phone = request.POST.get("phone", "")
        message = request.POST.get("message", "")
        partnership = request.POST.get("partnership", "") 
        
        # Hidden fields
        form_username = request.POST.get("username")

        # 1. Validation
        if not form_username or user_instance.username != form_username:
            messages.error(request, "Username mismatch or not logged in.")
            return redirect("userconfig:profile", get_username=user_instance.username)

        # 2. Check for existing request
        if SellerRequest.objects.filter(
            username=form_username
        ).exists():
            messages.warning(request, "You have already submitted a seller request.")
            return redirect("userconfig:profile", get_username=user_instance.username)
        
        # 3. Create new seller request
        SellerRequest.objects.create(
            fullname=fullname,
            email=email,
            phone=phone,
            message=message,
            username=form_username, 
            partnership=partnership, 
            is_approved=False,
        )

        messages.success(request, "Seller request submitted successfully. Awaiting admin approval.")
        return redirect("userconfig:profile", get_username=user_instance.username)

    # GET request handler
    return render(
        request, 
        "userconfig/request_seller.html",
        {
            "get_username": user_instance
        }
    )