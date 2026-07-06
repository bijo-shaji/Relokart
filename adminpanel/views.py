from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
# from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q, Sum, Count # CORRECTED: Added Sum and Count imports
import random, string
# from django.conf import settings
from .models import Accommodation, ShoppingItem
from userconfig.models import (
    SellerRequest,
    CustomUser,
    BookingPaymentRecord,
    ShoppingPaymentRecord,
    RoomPaymentRecord,
)
# Removed imports for CSV and HttpResponse as they are no longer needed for report generation
# from django.http import HttpResponse 
# import csv


def is_superuser(user):
    return user.is_superuser


def index(request):
    # SECURITY CHECK: Ensure only authenticated superusers can access the admin dashboard
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.error(request, "Access Denied. Please log in as a superuser.")
        return redirect("userconfig:login")
        
    return render(request, "index.html")


def add_accommodation(request):
    return render(request, "accommodation/add_accommodation.html")


def save_accommodation(request):
    if request.method == "POST":

        # Basic Details
        name = request.POST.get("name") or "Unknown Accommodation"
        location = request.POST.get("location") or "Unknown Location"
        category = request.POST.get("category") or "Uncategorized"
        owner_name = request.POST.get("owner_name") or "Unknown Owner"

        # Availability Details - Numeric fields
        try:
            rooms = int(request.POST.get("rooms") or 0)
            rent = float(request.POST.get("rent") or 0)
            rating = float(request.POST.get("rating") or 0.0)

        except (ValueError, TypeError):
            messages.error(request, "Invalid numeric input.")
            return redirect("adminpanel:add_accommodation")

        # Contact Details
        contact = request.POST.get("contact") or 0

        image_1 = request.FILES.get("image_1")
        if not image_1:
            image_1 = "z_index/sample.jpg"

        image_2 = request.FILES.get("image_2")
        if not image_2:
            image_2 = "z_index/sample.jpg"

        map_url = request.POST.get("map_url") or "https://www.google.com/unknown"
        description = request.POST.get("description") or "No description provided"

        if Accommodation.objects.filter(name=name).exists():
            messages.error(
                request, f"Accommodation with the name '{name}' already exists."
            )
            return redirect("adminpanel:add_accommodation")

        try:
            Accommodation.objects.create(
                name=name, location=location, category=category, owner_name=owner_name,
                rooms=rooms, rent=rent, rating=rating, contact=contact,
                image_1=image_1, image_2=image_2, map_url=map_url, description=description,
                created_by=request.user,
            )
            messages.success(request, "Accommodation added successfully.")
            return redirect("adminpanel:add_accommodation")

        except Exception as e:
            messages.error(request, f"Error occurred: {str(e)}")
            return redirect("adminpanel:add_accommodation")

    return render(request, "add_accommodation.html")


def view_accommodation(request):
    accommodations = Accommodation.objects.all()
    return render(
        request,
        "accommodation/view_accommodation.html",
        {"accommodations": accommodations},
    )


# Edit Accommodation
def edit_accommodation(request, id):
    accommodations = get_object_or_404(Accommodation, id=id)
    return render(
        request,
        "accommodation/edit_accommodation.html",
        {"accommodations": accommodations},
    )


def update_accommodation(request, id):
    accommodation = get_object_or_404(Accommodation, id=id)

    if request.method == "POST":
        name = request.POST.get("name") or "Unknown Accommodation"
        location = request.POST.get("location") or "Unknown Location"
        category = request.POST.get("category") or "Uncategorized"
        owner_name = request.POST.get("owner_name") or "Unknown Owner"

        contact = request.POST.get("contact") or 0

        map_url = request.POST.get("map_url") or "https://www.google.com/unknown"
        description = request.POST.get("description") or "No Description Provided"

        try:
            rooms = int(request.POST.get("rooms") or 0)
            rent = float(request.POST.get("rent") or 0)
            rating = float(request.POST.get("rating") or 0.0)
        except (ValueError, TypeError):
            messages.error(request, "Invalid numeric input.")
            return redirect("adminpanel:edit_accommodation", id=id)

        image_1 = (
            request.FILES.get("image_1")
            or accommodation.image_1
            or "z_index/sample.jpg"
        )
        image_2 = (
            request.FILES.get("image_2")
            or accommodation.image_2
            or "z_index/sample.jpg"
        )

        # Update values to model
        accommodation.name = name
        accommodation.location = location
        accommodation.category = category
        accommodation.owner_name = owner_name
        accommodation.rooms = rooms
        accommodation.rent = rent
        accommodation.rating = rating
        accommodation.contact = contact
        accommodation.map_url = map_url
        accommodation.description = description
        accommodation.image_1 = image_1
        accommodation.image_2 = image_2

        accommodation.save()
        messages.success(request, "Accommodation updated successfully.")
        return redirect("adminpanel:edit_accommodation", id=id)

    return render(request, "edit_accommodation.html", {"accommodations": accommodation})


def toggle_accommodation(request, id):
    accommodation = get_object_or_404(Accommodation, id=id)
    accommodation.is_active = not accommodation.is_active
    accommodation.save()
    status = "activated" if accommodation.is_active else "deactivated"
    messages.success(request, f"Accommodation {status} successfully.")
    return redirect("adminpanel:view_accommodation")


def delete_accommodation(request, id):
    if not request.user.is_authenticated: 
        messages.error(request, "You need to log in to delete an accommodation.")
        return redirect("userconfig:login") 

    accommodation = get_object_or_404(Accommodation, id=id)
    name = accommodation.name
    accommodation.delete()
    messages.success(request, f"{name} deleted successfully.")
    return redirect("adminpanel:view_accommodation")


def add_shopping(request):
    return render(request, "shopping/add_shopping.html")


def save_shopping(request):
    if request.method == "POST":
        name = request.POST.get("name")
        category = request.POST.get("category")

        try:
            items_left = int(request.POST.get("items_left", 1))
            if items_left < 0:
                items_left = 1
        except (ValueError, TypeError):
            items_left = 1

        try:
            rating = float(request.POST.get("rating", 1.0))
        except (TypeError, ValueError):
            rating = 1

        caption = request.POST.get("caption")
        description = request.POST.get("description")

        image_1 = request.FILES.get("image_1")
        if not image_1:
            image_1 = "z_index/sample.jpg"

        image_2 = request.FILES.get("image_2")
        if not image_2:
            image_2 = "z_index/sample.jpg"

        image_3 = request.FILES.get("image_3")
        if not image_2:
            image_2 = "z_index/sample.jpg"

        try:
            price = int(request.POST.get("price") or 0)

        except ValueError:
            messages.error(request, "Invalid price format.")
            return redirect("adminpanel:add_shopping")

        if not name or not category:
            messages.error(request, "Name and Category are required.")
            return redirect("adminpanel:add_shopping")

        get_username = request.POST.get("get_username")
        get_user_role = request.POST.get("get_user_role")

        if not get_username:
            messages.error(request, "Login requirred.")
            return redirect("adminpanel:add_shopping")

        if ShoppingItem.objects.filter(name=name).exists():
            messages.error(request, f"Item with the name '{name}' already exists.")
            return redirect("adminpanel:add_shopping")

        try:
            ShoppingItem.objects.create(
                name=name, category=category, items_left=items_left, price=price,
                rating=rating, caption=caption, description=description,
                image_1=image_1, image_2=image_2, image_3=image_3,
                get_username=get_username, get_user_role=get_user_role,
            )
            messages.success(request, "Product saved successfully.")
            return redirect("adminpanel:add_shopping")

        except Exception as e:
            messages.error(request, f"Error saving product: {str(e)}")
            return redirect("adminpanel:add_shopping")

    return render(request, "add_shopping.html")


def view_shopping(request):
    query = request.GET.get("q", "").strip()
    items = ShoppingItem.objects.all()

    if query:
        items = items.filter(
            Q(get_username__icontains=query)
            | Q(get_user_role__icontains=query)
            | Q(is_active__icontains=query)
            | Q(name__icontains=query)
            | Q(category__icontains=query)
        )

    return render(
        request,
        "shopping/view_shopping.html",
        {
            "items": items,
            "query": query,
        },
    )


def view_shopping_report(request):
    # Enforce Admin/Superuser access control
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.error(request, "Access Denied. Administrator login required.")
        return redirect("userconfig:login")

    EXCLUDE_IDS = ["TEMP_SHOPPING_INIT", "TEMP_PAYMENT_INIT", ""] 
    
    # 1. Fetch sales records, filtering for successful and valid transactions
    sales_records = ShoppingPaymentRecord.objects.filter(
        product_ordered=True 
    ).exclude(
        tracking_id__in=EXCLUDE_IDS
    ).order_by('product_name')

    # 2. Calculate Totals (Sum all product prices)
    grand_total = sales_records.aggregate(total=Sum('product_price'))['total'] or 0.00
    
    # 3. Aggregate data by product for the list view
    product_summary_qs = sales_records.values('product_name').annotate(
        units_sold=Count('id'), 
        total_revenue_per_product=Sum('product_price')
    )
    
    # 4. Process QuerySet to calculate Average Price in Python (fixes template error)
    product_data = []
    for product in product_summary_qs:
        # Calculate Average Unit Price safely
        units = product['units_sold']
        # Convert DecimalField result to float for accurate division
        revenue = float(product['total_revenue_per_product']) 
        
        # Ensure division by zero is handled before calculation
        avg_price = (revenue / units) if units and revenue else 0.00
        
        product_data.append({
            'product_name': product['product_name'],
            'units_sold': product['units_sold'],
            'total_revenue_per_product': revenue,
            'average_unit_price': avg_price
        })

    context = {
        'product_summary': product_data,
        'grand_total': grand_total,
    }

    # 5. Render the new report template
    return render(request, "shopping/shopping_sales_report.html", context)


def shopping_status(request, id):
    item = get_object_or_404(ShoppingItem, id=id)
    item.is_active = not item.is_active
    item.save()
    status = "activated" if item.is_active else "deactivated"
    messages.success(request, f"Item {status} successfully.")
    return redirect("adminpanel:view_shopping")


def edit_shopping(request, id):
    item = get_object_or_404(ShoppingItem, id=id)

    return render(request, "shopping/edit_shopping.html", {"item": item})


def update_shopping(request, id):
    item = get_object_or_404(ShoppingItem, id=id)

    if request.method == "POST":
        name = request.POST.get("name")
        category = request.POST.get("category")

        try:
            items_left = int(request.POST.get("items_left") or 1)
            if items_left < 0:
                items_left = 1
        except (ValueError, TypeError):
            items_left = 1

        description = request.POST.get("description")

        try:
            rating = float(request.POST.get("rating", 1.0))
        except (TypeError, ValueError):
            rating = 1

        caption = request.POST.get("caption")

        try:
            price = int(request.POST.get("price") or 0)
        except ValueError:
            messages.error(request, "Invalid price format.")
            return redirect("adminpanel:edit_shopping", id=id)

        image_1 = request.FILES.get("image_1") or item.image_1 or "z_index/sample.jpg"
        image_2 = request.FILES.get("image_2") or item.image_2 or "z_index/sample.jpg"
        image_3 = request.FILES.get("image_3") or item.image_3 or "z_index/sample.jpg"

        if not name or not category:
            messages.error(request, "Name and Category are required.")
            return redirect("adminpanel:edit_shopping", id=id)

        get_username = request.POST.get("get_username")
        get_user_role = request.POST.get("get_user_role")

        if not get_username:
            messages.error(request, "Login requirred.")
            return redirect("adminpanel:add_shopping")

        item.name = name
        item.category = category
        item.items_left = items_left
        item.description = description
        item.price = price
        item.rating = rating
        item.caption = caption
        item.image_1 = image_1
        item.image_2 = image_2
        item.image_3 = image_3
        item.get_username = get_username
        item.get_user_role = get_user_role

        item.save()
        messages.success(request, "Product updated successfully.")
        return redirect("adminpanel:edit_shopping", id=id)

    return render(request, "shopping/edit_shopping.html", {"item": item})


def delete_shopping(request, id):
    if not request.user.is_authenticated:
        messages.error(request, "You need to log in to delete an item.")
        return redirect("userconfig:login") 
        
    item = get_object_or_404(ShoppingItem, id=id)
    name = item.name
    item.delete()
    messages.success(request, f"{name} deleted successfully.")
    return redirect("adminpanel:view_shopping")


# ====================================================================================================================================
# == Seller ======


def view_seller(request):
    filter_status = request.GET.get('status', 'all')
    seller = SellerRequest.objects.all().order_by("-id")
    
    if filter_status == 'active':
        seller = seller.filter(is_approved=True)
    elif filter_status == 'pending':
        seller = seller.filter(is_approved=False)

    return render(request, "seller/view_seller.html", {
        "seller": seller, 
        "current_status": filter_status 
    })


def seller_status(request, id):
    seller = get_object_or_404(SellerRequest, id=id)
    seller.is_approved = not seller.is_approved

    try:
        user = CustomUser.objects.get(
            username__iexact=seller.username, email__iexact=seller.email
        )
    except CustomUser.DoesNotExist:
        messages.error(request, "User not found. User credintials may be changed.")
        return redirect("adminpanel:view_seller")

    user.is_user = True
    if seller.is_approved:
        user.is_seller = True
        status = "Approved"
    else:
        user.is_seller = False
        status = "Rejected"

    seller.save()
    user.save()

    messages.success(request, f"Seller {status} successfully.")
    return redirect("adminpanel:view_seller")


def delete_seller(request, id):
    if not request.user.is_authenticated:
        messages.error(request, "You need to log in to delete an item.")
        return redirect("userconfig:login")
        
    seller = get_object_or_404(SellerRequest, id=id)
    seller.delete()
    messages.success(request, "Seller deleted successfully.")
    return redirect("adminpanel:view_seller")


# ====================================================================================================================================
# == CustomUser ======


def view_user(request):
    user = CustomUser.objects.all().order_by("-id")
    return render(request, "user/view_user.html", {"users": user})


def delete_user(request, id):
    if request.method == "POST":
        user = get_object_or_404(CustomUser, id=id)
        user.delete()
        messages.success(request, "User deleted successfully.")
    return redirect("adminpanel:view_user")


# =============================================================================================================================/
# ========================================== ROOM-BOOKING-DETAILS =============================================================/
# =============================================================================================================================/

def view_room_bookings(request):
    # RESTORED TO ORIGINAL SIMPLIFIED LOGIC
    rooms = RoomPaymentRecord.objects.all().order_by("-created_at")
    return render(
        request, "transaction/view_room_bookings.html", {"rooms": rooms}
    )


def room_booking_id():
    """Generate a unique 12-digit room booking id starting with '44'"""
    while True:
        first_two_digits = "44"
        remaining_digits = "".join(random.choices(string.digits, k=10))
        booking_id = first_two_digits + remaining_digits
        if not RoomPaymentRecord.objects.filter(tracking_id=booking_id).exists():
            return booking_id

# REMOVED: generate_room_report function

def delete_room_bookings(request, id):
    if request.method == "POST":
        rooms = get_object_or_404(RoomPaymentRecord, id=id)
        rooms.delete()
        messages.success(request, "Data deleted successfully")
    return redirect("adminpanel:view_room_bookings")


def reset_room_bookings(request):
    if request.method == "POST":
        rooms = RoomPaymentRecord.objects.all()
        rooms.delete()
        messages.success(request, "Table reset successful")
    return redirect("adminpanel:view_room_bookings")


def fix_room_tracking_ids(request):
    """Ensure all RoomPaymentRecord rows have a valid tracking_id.
    Replace placeholder TEMP_ROOM_INIT values with generated unique IDs.
    """
    if request.method == 'POST':
        updated = 0
        for r in RoomPaymentRecord.objects.filter(tracking_id__in=['TEMP_ROOM_INIT', None, '']):
            r.tracking_id = room_booking_id()
            r.save()
            updated += 1
        messages.success(request, f"Fixed tracking IDs for {updated} rows.")
    return redirect('adminpanel:view_room_bookings')


def room_bookings_report(request):
    # Render a simple report table: user_name, room_name, room_rent, created_at
    rooms = RoomPaymentRecord.objects.filter(room_booked=True).order_by('-created_at')
    total_rent = rooms.aggregate(total=Sum('room_rent'))['total'] or 0.00
    return render(request, 'transaction/room_bookings_report.html', {
        'rooms': rooms,
        'total_rent': total_rent,
    })


def booking_id():
    """Generate a unique 12-digit booking id starting with '33' for luggage bookings"""
    while True:
        first_two = '33'
        rest = ''.join(random.choices(string.digits, k=10))
        bid = first_two + rest
        if not BookingPaymentRecord.objects.filter(tracking_id=bid).exists():
            return bid


def fix_booking_tracking_ids(request):
    if request.method == 'POST':
        updated = 0
        for b in BookingPaymentRecord.objects.filter(tracking_id__in=['TEMP_TRACK_INIT', None, '']):
            b.tracking_id = booking_id()
            b.save()
            updated += 1
        messages.success(request, f'Fixed tracking IDs for {updated} rows.')
    return redirect('adminpanel:view_booking')


def booking_report(request):
    bookings = BookingPaymentRecord.objects.filter(quantity__gt=0).order_by('-created_at')
    total_fare = bookings.aggregate(total=Sum('fare'))['total'] or 0.00
    return render(request, 'transaction/booking_report.html', {
        'bookings': bookings,
        'total_fare': total_fare,
    })

# ------------------------------------------------------------------------- #
# Toggle the 'ordered' status of a transaction; By default = 'True'          
# If user canceled order, set to 'False'                                    
# ------------------------------------------------------------------------- #
def room_booked(request, id):
    if request.method == "POST":
        rooms = get_object_or_404(RoomPaymentRecord, id=id)
        rooms.room_booked = not rooms.room_booked
        rooms.save()
    return redirect("adminpanel:view_room_bookings")


# Toggle the 'delivered' status of a transaction.
# --------------------------------------------------------------------------
def room_given(request, id):
    if request.method == "POST":
        rooms = get_object_or_404(RoomPaymentRecord, id=id)
        rooms.room_given = not rooms.room_given
        rooms.save()
    return redirect("adminpanel:view_room_bookings")


# ==================================================================================================================================/
# ========================================== BOOKING-DETAILS =======================================================================/
# ==================================================================================================================================/


# To view all the luggage bookings
# -------------------------------------------------------------------------------------------
def view_booking(request):
    booking = BookingPaymentRecord.objects.all().order_by("-created_at")
    return render(request, "transaction/view_bookings.html", {"booking": booking})


# To delete a particular luggage booking based on id
# -------------------------------------------------------------------------------------------
def delete_booking(request, id):
    if request.method == "POST":
        booking = get_object_or_404(BookingPaymentRecord, id=id)
        booking.delete()
        messages.success(request, "Booking deleted successfully")
    return redirect("adminpanel:view_booking")


# To delete all luggage bookings at once ie; Reset Table
# -------------------------------------------------------------------------------------------
def reset_booking(request):
    if request.method == "POST":
        booking = BookingPaymentRecord.objects.all()
        booking.delete()
        messages.success(request, "Booking table reset successful")
    return redirect("adminpanel:view_booking")


# Toggle the status of a Luggage Booking; By default = 'False'
# If picked luggage, set to 'True'
# -------------------------------------------------------------------------------------------
def luggage_picked(request, id):
    if request.method == "POST":
        booking = get_object_or_404(BookingPaymentRecord, id=id)
        booking.luggage_picked = not booking.luggage_picked
        booking.save()
    return redirect("adminpanel:view_booking")


# If luggage on the way, set to 'True'
# -------------------------------------------------------------------------------------------
def luggage_on_the_way(request, id):
    if request.method == "POST":
        booking = get_object_or_404(BookingPaymentRecord, id=id)
        booking.luggage_on_the_way = not booking.luggage_on_the_way
        booking.save()
    return redirect("adminpanel:view_booking")


# If luggage on the way, set to 'True'
# -------------------------------------------------------------------------------------------
def luggage_delivered(request, id):
    if request.method == "POST":
        booking = get_object_or_404(BookingPaymentRecord, id=id)
        booking.luggage_delivered = not booking.luggage_delivered
        booking.save()
    return redirect("adminpanel:view_booking")


# ==================================================================================================================================/
# ========================================== SHOPPING-DETAILS ======================================================================/
# ==================================================================================================================================/


# To view all the product shopping
# -------------------------------------------------------------------------------------------
def view_user_shopping(request):
    # Exclude temporary tracking placeholders from the main listing if present
    EXCLUDE_IDS = ["TEMP_SHOPPING_INIT", ""]
    shopping = (
        ShoppingPaymentRecord.objects.exclude(tracking_id__in=EXCLUDE_IDS)
        .all()
        .order_by("-created_at")
    )
    return render(request, "transaction/view_user_shopping.html", {"shopping": shopping})


# Toggle the status of a Shopping Product; By default = 'True'
# If Product cancelled, set to 'False'
# -------------------------------------------------------------------------------------------
def product_ordered(request, id):
    if request.method == "POST":
        shopping = get_object_or_404(ShoppingPaymentRecord, id=id)
        shopping.product_ordered = not shopping.product_ordered
        shopping.save()
    return redirect("adminpanel:view_user_shopping")


# If Product Shipped, set to 'True'
# -------------------------------------------------------------------------------------------
def product_shipped(request, id):
    if request.method == "POST":
        shopping = get_object_or_404(ShoppingPaymentRecord, id=id)
        shopping.product_shipped = not shopping.product_shipped
        shopping.save()
    return redirect("adminpanel:view_user_shopping")


# If Product on the way, set to 'True'
# -------------------------------------------------------------------------------------------
def product_on_the_way(request, id):
    if request.method == "POST":
        shopping = get_object_or_404(ShoppingPaymentRecord, id=id)
        shopping.product_on_the_way = not shopping.product_on_the_way
        shopping.save()
    return redirect("adminpanel:view_user_shopping")


# If Product delivered, set to 'True'
# -------------------------------------------------------------------------------------------
def product_delivered(request, id):
    if request.method == "POST":
        shopping = get_object_or_404(ShoppingPaymentRecord, id=id)
        shopping.product_delivered = not shopping.product_delivered
        shopping.save()
    return redirect("adminpanel:view_user_shopping")


def shopping_report(request):
    """Render a shopping report that lists shopping records and total amount collected."""
    shoppings = ShoppingPaymentRecord.objects.exclude(tracking_id__in=["TEMP_SHOPPING_INIT", ""]).order_by("-created_at")
    total_amount = shoppings.aggregate(total=Sum('product_price'))['total'] or 0.00
    return render(request, 'transaction/shopping_report.html', {
        'shoppings': shoppings,
        'total_amount': total_amount,
    })


def fix_shopping_tracking_ids(request):
    """Replace placeholder shopping tracking ids with unique generated ids."""
    if request.method == 'POST':
        updated = 0
        for s in ShoppingPaymentRecord.objects.filter(tracking_id__in=['TEMP_SHOPPING_INIT', None, '']):
            # generate a simple unique id starting with '55'
            while True:
                tid = '55' + ''.join(random.choices(string.digits, k=10))
                if not ShoppingPaymentRecord.objects.filter(tracking_id=tid).exists():
                    break
            s.tracking_id = tid
            s.save()
            updated += 1
        messages.success(request, f'Fixed tracking IDs for {updated} rows.')
    return redirect('adminpanel:view_user_shopping')