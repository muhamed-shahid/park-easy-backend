"""Online_Vehicle_Parking URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.loginn),
    path('login_post',views.login_post),
    path('adm_add_notification',views.adm_add_notification),
    path('adm_view_notification',views.adm_view_notification),
    path('adm_add_notification_post',views.adm_add_notification_post),
    path('adm_delete_notification/<id>',views.adm_delete_notification),
    path('adm_parking_manager_approvel',views.adm_parking_manager_approvel),
    path('adm_approved_parking_manager',views.adm_approved_parking_manager),
    path('adm_appprove_pm/<id>',views.adm_appprove_pm),
    path('adm_reject_pm/<id>',views.adm_reject_pm),

    path('adm_view_user',views.adm_view_user),
    path('adm_view_complaint',views.adm_view_complaint),
    path('adm_send_reply/<id>',views.adm_send_reply),
    path('adm_send_reply_post/<id>',views.adm_send_reply_post),
    path('adm_change_password',views.adm_change_password),
    path('adm_change_password_post',views.adm_change_password_post),
    path('adm_home',views.adm_home),
    path('logout',views.logout),


    path('pm_register',views.pm_register),
    path('pm_register_post',views.pm_register_post),
    path('pm_view_profile',views.pm_view_profile),
    path('pm_add_slot',views.pm_add_slot),
    path('pm_add_slot_post',views.pm_add_slot_post),
    path('pm_view_slot',views.pm_view_slot),
    path('pm_edit_slot_post/<id>',views.pm_edit_slot_post),
    path('pm_edit_slot/<id>',views.pm_edit_slot),
    path('pm_delete_slot/<id>',views.pm_delete_slot),
    path('pm_view_slotbooking_approval',views.pm_view_slotbooking_approval),
    path('pm_slotbooking_approve/<id>',views.pm_slotbooking_approve),
    path('pm_slotbooking_reject/<id>',views.pm_slotbooking_reject),
    path('pm_view_available_slots',views.pm_view_available_slots),
    path('pm_bill_entry/<id>',views.pm_bill_entry),
    path('pm_bill_entry_post/<id>',views.pm_bill_entry_post),
    path('pm_view_review',views.pm_view_review),
    path('pm_view_notification',views.pm_view_notification),
    path('pm_change_password',views.pm_change_password),
    path('pm_change_password_post',views.pm_change_password_post),
    path('pm_home',views.pm_home),
    path('pm_view_approved_slots',views.pm_view_approved_slots),
    path('pm_update_slot_status/<id>',views.pm_update_slot_status),
    path('pm_update_slot_status_post/<id>',views.pm_update_slot_status_post),
    path('and_login',views.and_login),
    path('and_register',views.and_register),
    path('and_view_profile',views.and_view_profile),
    path('and_view_approved_parking_location',views.and_view_approved_parking_location),
    path('and_view_available_slot',views.and_view_available_slot),
    path('and_book_slot',views.and_book_slot),
    path('and_view_booking_status',views.and_view_booking_status),
    path('and_view_bill_and_pay',views.and_view_bill_and_pay),
    path('and_view_review',views.and_view_review),
    path('and_view_notification',views.and_view_notification),
    path('and_change_password',views.and_change_password),
    path('and_view_parking_manager',views.and_view_parking_manager),
    path('and_view_slot',views.and_view_slot),
    path('and_give_review',views.and_give_review),
    path('and_send_comlaint',views.and_send_comlaint),
    path('and_view_reply',views.and_view_reply),
    path('make_payment',views.make_payment),
    path('pm_slotbooking_check_in/<id>',views.pm_slotbooking_check_in),
    path('pm_slotbooking_check_out/<id>',views.pm_slotbooking_check_out),








]
