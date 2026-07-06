# from django.urls import path
# from adminpanel import views

# app_name = "adminpanel"

# urlpatterns = [
#     path("", views.index, name="index"),
#     # /========================================================================================================================/
#     # ===== USER VALIDATION ===================================================================================================/
#     # /========================================================================================================================/
#     path("login/", views.admin_login, name="admin_login"),
#     path("logout/", views.admin_logout, name="admin_logout"),
#     # /========================================================================================================================/
#     # ===== ACCOMMODATION =====================================================================================================/
#     # /========================================================================================================================/
#     path("add-accommodation/", views.add_accommodation, name="add_accommodation"),
#     path("save-accommodation/", views.save_accommodation, name="save_accommodation"),
#     path("view-accommodation/", views.view_accommodation, name="view_accommodation"),
#     path(
#         "editpage-accommodation/<int:id>/",
#         views.edit_accommodation,
#         name="edit_accommodation",
#     ),
#     path(
#         "update-accommodation/<int:id>/",
#         views.update_accommodation,
#         name="update_accommodation",
#     ),
#     path(
#         "toggle-accommodation/toggle/<int:id>/",
#         views.toggle_accommodation,
#         name="toggle_accommodation",
#     ),
#     path(
#         "delete_accommodation/delete/<int:id>/",
#         views.delete_accommodation,
#         name="delete_accommodation",
#     ),
#     # /========================================================================================================================/
#     # ===== SHOPPING ==========================================================================================================/
#     # /========================================================================================================================/
#     path("add-shopping/", views.add_shopping, name="add_shopping"),
#     path("save-shopping/", views.save_shopping, name="save_shopping"),
#     path("view-shopping/", views.view_shopping, name="view_shopping"),
#     path("status-shopping/<int:id>/", views.shopping_status, name="view_shopping"),
#     path("edit-shopping/<int:id>/", views.edit_shopping, name="edit_shopping"),
#     path(
#         "shopping-status/status/<int:id>/",
#         views.shopping_status,
#         name="shopping_status",
#     ),
#     path("update-shopping/<int:id>/", views.update_shopping, name="update_shopping"),
#     path("delete-shopping/<int:id>/", views.delete_shopping, name="delete_shopping"),
#     # /----------------------------------------------------------------------------------/
#     # /----- SHOPPING TRACKING ----------------------------------------------------------/
#     # /----------------------------------------------------------------------------------/
#     path(
#         "view-user-bought-shopping", views.view_user_shopping, name="view_user_shopping"
#     ),
#     path(
#         "product-ordered/status/<int:id>/",
#         views.product_ordered,
#         name="product_ordered",
#     ),
#     path(
#         "product-shipped/status/<int:id>/",
#         views.product_shipped,
#         name="product_shipped",
#     ),
#     path(
#         "product-on-the-way/status/<int:id>/",
#         views.product_on_the_way,
#         name="product_on_the_way",
#     ),
#     path(
#         "product-delivered/status/<int:id>/",
#         views.product_delivered,
#         name="product_delivered",
#     ),
#     # /========================================================================================================================/
#     # ===== PROMOTE/DEMOTE SELLER =============================================================================================/
#     # /========================================================================================================================/
#     path("view-seller/", views.view_seller, name="view_seller"),
#     path("seller-status/status/<int:id>/", views.seller_status, name="seller_status"),
#     path("delete-seller/<int:id>/", views.delete_seller, name="delete_seller"),
#     # /========================================================================================================================/
#     # ===== PROMOTE/DEMOTE USER ===============================================================================================/
#     # /========================================================================================================================/
#     path("view-user/", views.view_user, name="view_user"),
#     path("delete-user/<int:id>/", views.delete_user, name="delete_user"),
#     # /========================================================================================================================/
#     # ===== VIEW ROOM BOOKINGS =============================================================================================/
#     # /========================================================================================================================/
#     path("view-room-bookings/", views.view_room_bookings, name="view_room_bookings"),
#     path(
#         "delete-transaction/<int:id>/",
#         views.delete_room_bookings,
#         name="delete_room_bookings",
#     ),
#     path(
#         "reset-room-bookings-table/",
#         views.reset_room_bookings,
#         name="reset_room_bookings",
#     ),
#     path("room-booked/status/<int:id>/", views.room_booked, name="room_booked"),
#     path("room-given/status/<int:id>/", views.room_given, name="room_given"),
#     path(
#         "delivered/status/<int:id>/", views.product_delivered, name="product_delivered"
#     ),
#     # /========================================================================================================================/
#     # ===== LUGGAGE BOOKINGS ==================================================================================================/
#     # /========================================================================================================================/
#     path("view-bookings/", views.view_booking, name="view_booking"),
#     path("delete-bookings/<int:id>/", views.delete_booking, name="delete_booking"),
#     path("reset-bookings-table/", views.reset_booking, name="reset_booking"),
#     # /-----------------------------------------------------------------------------------------------------------------------/
#     # /----- LUGGAGE TRACKING ------------------------------------------------------------------------------------------------/
#     # /-----------------------------------------------------------------------------------------------------------------------/
#     path(
#         "luggage-picked/status/<int:id>/", views.luggage_picked, name="luggage_picked"
#     ),
#     path(
#         "luggage-on-the-way/status/<int:id>/",
#         views.luggage_on_the_way,
#         name="luggage_on_the_way",
#     ),
#     path(
#         "luggage-delivered/status/<int:id>/",
#         views.luggage_delivered,
#         name="luggage_delivered",
#     ),
# ]
from django.urls import path
from adminpanel import views

app_name = "adminpanel"

urlpatterns = [
    path("", views.index, name="index"),
    # /========================================================================================================================/
    # ===== USER VALIDATION (Using login/logout from userconfig.urls) ==========================================================/
    # /========================================================================================================================/
    # path("login/", views.admin_login, name="admin_login"), # REMOVED
    # path("logout/", views.admin_logout, name="admin_logout"), # REMOVED
    # /========================================================================================================================/
    # ===== ACCOMMODATION =====================================================================================================/
    # /========================================================================================================================/
    path("add-accommodation/", views.add_accommodation, name="add_accommodation"),
    path("save-accommodation/", views.save_accommodation, name="save_accommodation"),
    path("view-accommodation/", views.view_accommodation, name="view_accommodation"),
    path(
        "editpage-accommodation/<int:id>/",
        views.edit_accommodation,
        name="edit_accommodation",
    ),
    path(
        "update-accommodation/<int:id>/",
        views.update_accommodation,
        name="update_accommodation",
    ),
    path(
        "toggle-accommodation/toggle/<int:id>/",
        views.toggle_accommodation,
        name="toggle_accommodation",
    ),
    path(
        "delete_accommodation/delete/<int:id>/",
        views.delete_accommodation,
        name="delete_accommodation",
    ),
    # /========================================================================================================================/
    # ===== SHOPPING ==========================================================================================================/
    # /========================================================================================================================/
    path("add-shopping/", views.add_shopping, name="add_shopping"),
    path("save-shopping/", views.save_shopping, name="save_shopping"),
    path("view-shopping/", views.view_shopping, name="view_shopping"),
    
    # --- ADDED NEW ROUTE FOR SALES REPORT PAGE ---
    path(
        "view-sales-report/", 
        views.view_shopping_report, 
        name="view_shopping_report"
    ),
    # -------------------------------------------
    
    path("status-shopping/<int:id>/", views.shopping_status, name="view_shopping"),
    path("edit-shopping/<int:id>/", views.edit_shopping, name="edit_shopping"),
    path(
        "shopping-status/status/<int:id>/",
        views.shopping_status,
        name="shopping_status",
    ),
    path("update-shopping/<int:id>/", views.update_shopping, name="update_shopping"),
    path("delete-shopping/<int:id>/", views.delete_shopping, name="delete_shopping"),
    # /----------------------------------------------------------------------------------/
    # /----- SHOPPING TRACKING ----------------------------------------------------------/
    # /----------------------------------------------------------------------------------/
    path(
        "view-user-bought-shopping", views.view_user_shopping, name="view_user_shopping"
    ),
    # Shopping reports and utilities
    path("shopping-report/", views.shopping_report, name="shopping_report"),
    path("fix-shopping-tracking-ids/", views.fix_shopping_tracking_ids, name="fix_shopping_tracking_ids"),
    path(
        "product-ordered/status/<int:id>/",
        views.product_ordered,
        name="product_ordered",
    ),
    path(
        "product-shipped/status/<int:id>/",
        views.product_shipped,
        name="product_shipped",
    ),
    path(
        "product-on-the-way/status/<int:id>/",
        views.product_on_the_way,
        name="product_on_the_way",
    ),
    path(
        "product-delivered/status/<int:id>/",
        views.product_delivered,
        name="product_delivered",
    ),
    # /========================================================================================================================/
    # ===== PROMOTE/DEMOTE SELLER =============================================================================================/
    # /========================================================================================================================/
    path("view-seller/", views.view_seller, name="view_seller"),
    path("seller-status/status/<int:id>/", views.seller_status, name="seller_status"),
    path("delete-seller/<int:id>/", views.delete_seller, name="delete_seller"),
    # /========================================================================================================================/
    # ===== PROMOTE/DEMOTE USER ===============================================================================================/
    # /========================================================================================================================/
    path("view-user/", views.view_user, name="view_user"),
    path("delete-user/<int:id>/", views.delete_user, name="delete_user"),
    # /========================================================================================================================/
    # ===== VIEW ROOM BOOKINGS =============================================================================================/
    # /========================================================================================================================/
    path("view-room-bookings/", views.view_room_bookings, name="view_room_bookings"),
    path(
        "delete-transaction/<int:id>/",
        views.delete_room_bookings,
        name="delete_room_bookings",
    ),
    path(
        "reset-room-bookings-table/",
        views.reset_room_bookings,
        name="reset_room_bookings",
    ),
    path("fix-room-tracking-ids/", views.fix_room_tracking_ids, name="fix_room_tracking_ids"),
    path("room-bookings-report/", views.room_bookings_report, name="room_bookings_report"),
    path("room-booked/status/<int:id>/", views.room_booked, name="room_booked"),
    path("room-given/status/<int:id>/", views.room_given, name="room_given"),
    path(
        "delivered/status/<int:id>/", views.product_delivered, name="product_delivered"
    ),
    # /========================================================================================================================/
    # ===== LUGGAGE BOOKINGS ==================================================================================================/
    # /========================================================================================================================/
    path("view-bookings/", views.view_booking, name="view_booking"),
    path("booking-report/", views.booking_report, name="booking_report"),
    path("fix-booking-tracking-ids/", views.fix_booking_tracking_ids, name="fix_booking_tracking_ids"),
    path("delete-bookings/<int:id>/", views.delete_booking, name="delete_booking"),
    path("reset-bookings-table/", views.reset_booking, name="reset_booking"),
    # /-----------------------------------------------------------------------------------------------------------------------/
    # /----- LUGGAGE TRACKING ------------------------------------------------------------------------------------------------/
    # /-----------------------------------------------------------------------------------------------------------------------/
    path(
        "luggage-picked/status/<int:id>/", views.luggage_picked, name="luggage_picked"
    ),
    path(
        "luggage-on-the-way/status/<int:id>/",
        views.luggage_on_the_way,
        name="luggage_on_the_way",
    ),
    path(
        "luggage-delivered/status/<int:id>/",
        views.luggage_delivered,
        name="luggage_delivered",
    ),
]