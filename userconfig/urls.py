# from django.urls import path
# from userconfig import views, checkout

# app_name = "userconfig"

# urlpatterns = [
#     # /========================================================================================================================/
#     # /===== MAIN SECTION =====================================================================================================/
#     # /========================================================================================================================/
#     path("", views.index, name="index"),
#     path("about-us/", views.about, name="about"),
#     path("contact-us/", views.contact, name="contact"),
#     # /========================================================================================================================/
#     # /===== USER VALIDATION SECTION ==========================================================================================/
#     # /========================================================================================================================/
#     path("register/", views.register, name="register"),
#     path("login/", views.login, name="login"),
#     path("logout/", views.logout_user, name="logout"),
#     path("forgot-password?/", views.forgotpassword, name="forgot_password"),
#     # /========================================================================================================================/
#     # /===== USER PROFILE SECTION =============================================================================================/
#     # /========================================================================================================================/
#     path("profile/<str:get_username>/", views.profile, name="profile"),
#     path("edit-profile/<str:get_username>/", views.editprofile, name="edit_profile"),
#     # /========================================================================================================================/
#     # /===== SHOPPING SECTION =================================================================================================/
#     # /========================================================================================================================/
#     path("shop-products/", views.shop_products, name="shop"),
#     path(
#         "shop-filtered/<str:shopping_name>/", views.shopfiltered, name="shop_filtered"
#     ),
#     # -------------------------------------------------------------------------------------------------------------------------/
#     path("add-products/<str:get_username>/", views.addproduct, name="add_product"),
#     path("save-products/<str:get_username>/", views.saveproduct, name="save_product"),
#     path(
#         "edit-products/<str:get_username>/edit/<int:id>/",
#         views.editproduct,
#         name="edit_product",
#     ),
#     path(
#         "disable-products/<str:get_username>/remove/<int:id>/",
#         views.disableproduct,
#         name="disable_product",
#     ),
#     # -------------------------------------------------------------------------------------------------------------------------/
#     path(
#         "shopping-payment/",
#         checkout.start_shopping_payment,
#         name="start_shopping_payment",
#     ),
#     path(
#         "shopping-success/",
#         checkout.shopping_payment_success,
#         name="shopping_payment_success",
#     ),
#     path(
#         "shopping-tracking/<int:tk_id>/",
#         views.shopping_tracking,
#         name="shopping_tracking",
#     ),
#     # /========================================================================================================================/
#     # ===== BOOKINGS ==========================================================================================================/
#     # /========================================================================================================================/
#     path("bookings/<str:get_username>/", views.bookings, name="bookings"),
#     path(
#         "booking-session/<str:get_username>/",
#         views.booking_session,
#         name="booking_session",
#     ),
#     path("display-booking/", views.display_booking_data, name="display_booking_data"),
#     path("start-booking/", checkout.start_booking, name="start_booking"),
#     path("booking-success/", checkout.booking_success, name="booking_success"),
#     path(
#         "track-bookings/<int:tk_id>/", views.booking_tracking, name="booking_tracking"
#     ),
#     # /========================================================================================================================/
#     # ===== FEEDBACK MAIL =====================================================================================================/
#     # /========================================================================================================================/
#     path(
#         "send-feedback-email/",
#         views.send_feedbackmail,
#         name="send_feedbackmail",
#     ),
#     # /========================================================================================================================/
#     # ===== ROOM BOOKINGS =====================================================================================================/
#     # /========================================================================================================================/
#     path("rooms/", views.rooms, name="rooms"),
#     path("room-filtered/<str:room_name>/", views.roomfiltered, name="roomfiltered"),
#     path("start-room-booking/", checkout.start_room_booking, name="start_room_booking"),
#     path(
#         "room-booking-success/",
#         checkout.room_booking_success,
#         name="room_booking_success",
#     ),
#     # /========================================================================================================================/
#     # ===== FEEDBACK MAIL =====================================================================================================/
#     # /========================================================================================================================/
#     path(
#         "request-seller/<str:get_username>/",
#         views.request_seller,
#         name="request_seller",
#     ),
#     # path("track-product/<int:tk_id>/", views.trackshopping, name="trackshopping"),
#     # path("verify-payment/", checkout.start_payment, name="start_payment"),
#     # path("payment-success/", checkout.payment_success, name="payment_success"),
# ]
from django.urls import path
from userconfig import views, checkout

app_name = "userconfig"

urlpatterns = [
    # /========================================================================================================================/
    # /===== MAIN SECTION =====================================================================================================/
    # /========================================================================================================================/
    path("", views.index, name="index"), # This maps to the root URL: http://127.0.0.1:8000/
    path("about-us/", views.about, name="about"),
    path("contact-us/", views.contact, name="contact"),
    # /========================================================================================================================/
    # /===== USER VALIDATION SECTION (Consolidated Login) =====================================================================/
    # /========================================================================================================================/
    path("register/", views.register, name="register"),
    path("login/", views.login, name="login"), # CONSOLIDATED LOGIN PAGE
    path("logout/", views.logout_user, name="logout"),
    path("forgot-password?/", views.forgotpassword, name="forgot_password"),
    # /========================================================================================================================/
    # /===== USER PROFILE SECTION =============================================================================================/
    # /========================================================================================================================/
    path("profile/<str:get_username>/", views.profile, name="profile"),
    path("edit-profile/<str:get_username>/", views.editprofile, name="edit_profile"),
    # /========================================================================================================================/
    # /===== SHOPPING SECTION =================================================================================================/
    # /========================================================================================================================/
    path("shop-products/", views.shop_products, name="shop"),
    path(
        "shop-filtered/<str:shopping_name>/", views.shopfiltered, name="shop_filtered"
    ),
    
    # --- ADDED NEW ROUTE FOR DYNAMIC SHOPPING CALCULATION PROCESSING ---
    path(
        "process-shopping-order/<str:product_name>/",
        views.process_shopping_order_session,
        name="process_shopping_order",
    ),
    # -------------------------------------------------------------------

    # -------------------------------------------------------------------------------------------------------------------------/
    # Public landing URL for Add Product (redirects sellers to their add-product page)
    path("add-product/", views.add_product_landing, name="add_product_landing"),
    path("add-products/<str:get_username>/", views.addproduct, name="add_product"),
    path("save-products/<str:get_username>/", views.saveproduct, name="save_product"),
    path(
        "edit-products/<str:get_username>/edit/<int:id>/",
        views.editproduct,
        name="edit_product",
    ),
    path(
        "disable-products/<str:get_username>/remove/<int:id>/",
        views.disableproduct,
        name="disable_product",
    ),
    # -------------------------------------------------------------------------------------------------------------------------/
    path(
        "shopping-payment/",
        checkout.start_shopping_payment,
        name="start_shopping_payment",
    ),
    path(
        "shopping-success/",
        checkout.shopping_payment_success,
        name="shopping_payment_success",
    ),
    path(
        "shopping-tracking/<str:tk_id>/",
        views.shopping_tracking,
        name="shopping_tracking",
    ),
    # /========================================================================================================================/
    # ===== BOOKINGS (Luggage) ================================================================================================/
    # /========================================================================================================================/
    path("bookings/<str:get_username>/", views.bookings, name="bookings"),
    path(
        "booking-session/<str:get_username>/",
        views.booking_session,
        name="booking_session",
    ),
    path("display-booking/", views.display_booking_data, name="display_booking_data"),
    path("start-booking/", checkout.start_booking, name="start_booking"),
    path("booking-success/", checkout.booking_success, name="booking_success"),
    path(
        "track-bookings/<int:tk_id>/", views.booking_tracking, name="booking_tracking"
    ),
    # /========================================================================================================================/
    # ===== FEEDBACK MAIL =====================================================================================================/
    # /========================================================================================================================/
    path(
        "send-feedback-email/",
        views.send_feedbackmail,
        name="send_feedbackmail",
    ),
    # /========================================================================================================================/
    # ===== ROOM BOOKINGS =====================================================================================================/
    # /========================================================================================================================/
    path("rooms/", views.rooms, name="rooms"),
    path("room-filtered/<str:room_name>/", views.roomfiltered, name="roomfiltered"),
    
    # --- ROUTE FOR DYNAMIC ROOM BOOKING CALCULATION PROCESSING ---
    path(
        "process-room-booking/<str:room_name>/",
        views.process_room_booking_session,
        name="process_room_booking",
    ),
    # -----------------------------------------------------------
    
    path("start-room-booking/", checkout.start_room_booking, name="start_room_booking"),
    path(
        "room-booking-success/",
        checkout.room_booking_success,
        name="room_booking_success",
    ),
    # Seller sales report (per-seller detailed breakdown)
    path(
        "seller-sales-report/<str:get_username>/",
        views.seller_sales_report,
        name="seller_sales_report",
    ),
    # /========================================================================================================================/
    # ===== SELLER REQUEST ====================================================================================================/
    # /========================================================================================================================/
    path(
        "request-seller/<str:get_username>/",
        views.request_seller,
        name="request_seller",
    ),
]