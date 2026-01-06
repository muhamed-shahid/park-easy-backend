from django.db import models

# Create your models here.


class login(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    user_type = models.CharField(max_length=100)

class notification(models.Model):
    Notification = models.CharField(max_length=100)
    date = models.CharField(max_length=100)


class parking_manager(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    photo = models.CharField(max_length=100)
    proof = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    latitude = models.CharField(max_length=100)
    longitude = models.CharField(max_length=100)
    LOGIN=models.ForeignKey(login, on_delete=models.CASCADE)


class user(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    LOGIN = models.ForeignKey(login, on_delete=models.CASCADE)


class slot(models.Model):
    status=models.CharField(max_length=100)
    slot_count = models.CharField(max_length=100)
    min_charge=models.CharField(max_length=100)
    PARKING_MANAGER = models.ForeignKey(parking_manager, on_delete=models.CASCADE)
    date = models.CharField(max_length=100)


class slot_booking(models.Model):
    SLOT = models.ForeignKey(slot, on_delete=models.CASCADE)
    USER = models.ForeignKey(user, on_delete=models.CASCADE)
    date = models.CharField(max_length=100)
    status = models.CharField(max_length=100)
    start_time=models.CharField(max_length=100)
    end_time=models.CharField(max_length=100)
    check_in=models.CharField(max_length=100,default=1)
    check_out=models.CharField(max_length=100,default=1)


class review(models.Model):
    USER = models.ForeignKey(user, on_delete=models.CASCADE)
    PARKING_MANAGER = models.ForeignKey(parking_manager, on_delete=models.CASCADE)
    review = models.CharField(max_length=100)
    date = models.CharField(max_length=100)

class complaint(models.Model):
    complaint = models.CharField(max_length=100)
    date = models.CharField(max_length=10)
    reply = models.CharField(max_length=100)
    reply_date = models.CharField(max_length=10)
    USER = models.ForeignKey(user, on_delete=models.CASCADE)

class bill(models.Model):
    amount=models.CharField(max_length=100)
    date = models.CharField(max_length=100)
    payment_date = models.CharField(max_length=10)
    payment_status = models.CharField(max_length=100)
    payment_type = models.CharField(max_length=10)
    SLOT_BOOKING = models.ForeignKey(slot_booking, on_delete=models.CASCADE)

