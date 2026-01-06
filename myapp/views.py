import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from .models import *

# Create your views here.



def loginn(request):
    return render(request,'login_index.html')

def login_post(request):
    uname = request.POST['textfield']
    pas = request.POST['textfield2']
    res=login.objects.filter(username=uname,password=pas)
    if res.exists():
        res=res[0]
        request.session['lid']=res.id
        request.session['lin']="lg"
        if res.user_type=="admin":
            return HttpResponse("<script>alert('login successfull');window.location='/adm_home'</script>")
        elif res.user_type=="parking_manager":
            request.session['lid'] = res.id
            return HttpResponse("<script>alert('login successfull');window.location='/pm_home'</script>")

    return HttpResponse("<script>alert('Login Unsuccessfull');window.location='/'</script>")


def adm_add_notification(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head']="ADD NOTIFICATION"
    return render(request, 'admin/add_notification.html')

def adm_add_notification_post(request):
    notiy = request.POST['textfield']
    i=notification.objects.filter(Notification = notiy)
    if i.exists():
        return HttpResponse("<script>alert('Already Added');window.location='/adm_add_notification'</script>")
    else:
        obj = notification()
        obj.Notification = notiy
        obj.date = datetime.datetime.now().strftime("%Y-%m-%d")
        obj.save()
        return HttpResponse("<script>alert('Added');window.location='/adm_add_notification'</script>")


def adm_view_notification(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "VIEW NOTIFICATION"
    notify = notification.objects.all()
    return render(request, 'admin/view_notification.html',{"view":notify})

def adm_delete_notification(request,id):
    notification.objects.get(id = id).delete()
    return HttpResponse("<script>alert('Deleted');window.location='/adm_view_notification'</script>")


def adm_parking_manager_approvel(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "REGISTERED PARKING MANAGERS"
    abc = parking_manager.objects.filter(LOGIN__user_type = 'pending')
    return render(request, 'admin/view_parking manager&approve.html',{"view":abc})

def adm_appprove_pm(request,id):
    login.objects.filter(id=id).update(user_type="parking_manager")
    import smtplib
    s = smtplib.SMTP(host='smtp.gmail.com', port=587)
    s.starttls()
    s.login("parkeasy125@gmail.com", "grmo ofie gvgs jpee")
    msg = MIMEMultipart()  # create a message.........."
    msg['From'] = "parkeasy125@gmail.com"
    msg['To'] = login.objects.filter(id=id)[0].username
    msg['Subject'] = "Your Request for Park Easy"
    body = "Your Request is Approved"
    msg.attach(MIMEText(body, 'plain'))
    s.send_message(msg)

    return HttpResponse("<script>alert('Approved');window.location='/adm_parking_manager_approvel'</script>")

def adm_reject_pm(request,id):
    login.objects.filter(id=id).update(user_type="rejected")
    import smtplib
    s = smtplib.SMTP(host='smtp.gmail.com', port=587)
    s.starttls()
    s.login("parkeasy125@gmail.com", "grmo ofie gvgs jpee")
    msg = MIMEMultipart()  # create a message.........."
    msg['From'] = "parkeasy125@gmail.com"
    msg['To'] = login.objects.filter(id=id)[0].username
    msg['Subject'] = "Your Request for Park Easy"
    body = "Your Request is Rejected"
    msg.attach(MIMEText(body, 'plain'))
    s.send_message(msg)
    return HttpResponse("<script>alert('Rejected');window.location='/adm_parking_manager_approvel'</script>")


def adm_approved_parking_manager(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "APPROVED PARKING MANAGER"
    cab = parking_manager.objects.filter(LOGIN__user_type = 'parking_manager')
    return render(request, 'admin/view_approved parking manager.html',{"view":cab})

def adm_view_user(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "USERS"
    data = user.objects.all()
    return render(request, 'admin/user_details.html',{"view":data})

def adm_view_complaint(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "COMPLAINTS"
    comp = complaint.objects.all()
    return render(request, 'admin/complaint.html',{"view":comp})

def adm_send_reply(request,id):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "SEND REPLY"
    return render(request, 'admin/send_reply.html',{"id":id})


def adm_send_reply_post(request,id):
    rep = request.POST['textfield']
    complaint.objects.filter(id=id).update(reply=rep,reply_date=datetime.datetime.now().strftime("%Y-%m-%d"))
    return HttpResponse("<script>alert('Reply Sent');window.location='/adm_view_complaint'</script>")

def adm_change_password(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "CHANGE PASSWORD"
    return render(request, 'admin/change_password.html')


def adm_change_password_post(request):
    cupass = request.POST['textfield']
    new_pass = request.POST['textfield2']
    confirm_pass = request.POST['textfield3']
    res=login.objects.filter(password=cupass,id=request.session['lid'])
    if res.exists():
        if new_pass == confirm_pass:
            login.objects.filter(id=request.session['lid']).update(password=new_pass)
            return HttpResponse("<script>alert('changed succesfully');window.location='/'</script>")
        return HttpResponse("<script>alert('password mismatch');window.location='/adm_change_password'</script>")
    return HttpResponse("<script>alert('Current Password Does Not Match');window.location='/adm_change_password'</script>")


def logout(request):
    request.session['lin']=""
    return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")


def adm_home(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    return render(request, 'admin/index.html')
#######################################################################

def pm_register(request):
    # if request.session['lin'] != "lg":
    #     return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    return render(request, 'signup_index.html')

def pm_register_post(request):
    name = request.POST['textfield']
    phone = request.POST['textfield2']
    place = request.POST['textfield10']
    post = request.POST['textfield3']
    pin = request.POST['textfield4']
    photo = request.FILES['fileField']
    proof = request.FILES['fileField2']
    email = request.POST['textfield5']

    latitude = request.POST['textfield6']
    longitude = request.POST['textfield8']
    password = request.POST['textfield9']
    confirm_password = request.POST['textfield7']

    d=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    fs=FileSystemStorage()
    fs.save(r"C:\Users\THANVEER AHMED\PycharmProjects\Online_Vehicle_Parking_new\myapp\static\image\\"+d+'.jpg',photo)
    path="/static/image/"+d+'.jpg'

    fs = FileSystemStorage()
    fs.save(r"C:\Users\THANVEER AHMED\PycharmProjects\Online_Vehicle_Parking_new\myapp\static\image\\" + d + '.pdf',
            proof)
    path1 = "/static/image/" + d + '.pdf'

    res = login.objects.filter(username=email)
    if res.exists():
        return HttpResponse("<script>alert('user already exist ');window.location='/pm_register'</script>")
    elif password == confirm_password:
        obj=login()
        obj.username=email
        obj.password=confirm_password
        obj.user_type='pending'
        obj.save()

        obj1=parking_manager()
        obj1.name=name
        obj1.phone=phone
        obj1.pin=pin
        obj1.place=place
        obj1.post=post
        obj1.email=email
        obj1.proof=path1
        obj1.photo=path
        obj1.latitude=latitude
        obj1.longitude=longitude
        obj1.LOGIN=obj
        obj1.save()
        return HttpResponse("<script>alert('Successfully registered ');window.location='/'</script>")
    else:
        return HttpResponse("<script>alert('password mismatch');window.location='/pm_register'</script>")







def pm_view_profile(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")

    data=parking_manager.objects.get(LOGIN=request.session['lid'])
    request.session['head'] = "MY PROFILE"
    return render(request, 'view_profile.html',{"data":data})

def pm_add_slot(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "ADD SLOT"
    return render(request, 'Add_slot.html')

def pm_add_slot_post(request):
    sl = request.POST['textfield']
    i=slot.objects.filter(slot_count = sl)
    if i.exists():
        return HttpResponse("<script>alert('Already Added');window.location='/pm_add_slot'</script>")
    else:
        obj = slot()
        obj.slot_count = sl
        obj.min_charge = "30"
        obj.status = "available"
        obj.PARKING_MANAGER_id = parking_manager.objects.get(LOGIN=request.session['lid']).id
        obj.date = datetime.datetime.now().strftime("%Y-%m-%d")
        obj.save()
        return HttpResponse("<script>alert('Added');window.location='/pm_add_slot'</script>")


def pm_edit_slot(request,id):
     data = slot.objects.get(id=id)
     if request.session['lin'] != "lg":
         return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")

     return render(request,'Edit_slot.html',{"view":data})

def pm_edit_slot_post(request,id):
    sl = request.POST['textfield']
    i = slot.objects.filter(slot_count=sl)
    if i.exists():
        return HttpResponse("<script>alert('Already Exist');window.location='/pm_view_slot'</script>")
    else:
        slot.objects.filter(id=id).update(slot_count=sl)

        return HttpResponse("<script>alert('Edited');window.location='/pm_view_slot'</script>")




def pm_view_slot(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "SLOTS"
    data=slot.objects.filter(PARKING_MANAGER__LOGIN=request.session['lid'])
    return render(request, 'view_slot.html',{"view":data})

def pm_delete_slot(request,id):
    slot.objects.get(id=id).delete()
    return HttpResponse("<script>alert('Slot Deleted');window.location='/pm_view_slot'</script>")


def pm_view_slotbooking_approval(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "SLOT BOOKINGS"
    data=slot_booking.objects.filter(status='pending')

    return render(request, 'view_slotbooking.html',{"view":data})

def pm_view_available_slots(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "VIEW AVAILABLE SLOT"
    data=slot_booking.objects.filter(status='Approved')
    return render(request, 'view_available_slot.html',{"view":data})

def pm_bill_entry(request,id):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "BILL"
    return render(request, 'bill_entry.html',{'id':id})


def pm_bill_entry_post(request,id):
    amount = request.POST['textfield']
    obj=bill()
    obj.amount=amount
    obj.date=datetime.datetime.now()
    obj.payment_date='pending'
    obj.payment_status ='pending'
    obj.payment_type = 'pending'
    obj.SLOT_BOOKING_id=id
    obj.save()
    return HttpResponse("<script>alert('Bill Added');window.location='/pm_view_slotbooking_approval'</script>")

def pm_view_review(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "REVIEWS"
    rev=review.objects.filter(PARKING_MANAGER__LOGIN_id=request.session['lid'])
    return render(request, 'view_review.html',{"view": rev})

def pm_view_notification(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "NOTIFICATIONS"
    notify = notification.objects.all()
    return render(request, 'view_notification.html', {"view": notify})

def pm_change_password(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "CHANGE PASSWORD"
    return render(request, 'change_password_pm.html')

def pm_change_password_post(request):
    cupass = request.POST['textfield']
    new_pass = request.POST['textfield2']
    confirm_pass = request.POST['textfield3']
    res=login.objects.filter(password=cupass,id=request.session['lid'])
    if res.exists():
        if new_pass == confirm_pass:
            login.objects.filter(id=request.session['lid']).update(password=new_pass)
            return HttpResponse("<script>alert('changed succesfully');window.location='/'</script>")
        return HttpResponse("<script>alert('password mismatch');window.location='/pm_change_password'</script>")
    return HttpResponse("<script>alert('Current Password Does Not Match');window.location='/pm_change_password'</script>")

def pm_home(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    return render(request, 'pm_index.html')

def pm_slotbooking_approve(request,id):

    slot_booking.objects.filter(id=id).update(status="Approved")
    return HttpResponse("<script>alert('Approved');window.location='/pm_view_slotbooking_approval'</script>")

def pm_slotbooking_check_in(request,id):
    slot_booking.objects.filter(id=id).update(check_in=datetime.datetime.now().strftime("%H:%M:%S"))
    return HttpResponse("<script>alert('Updated');window.location='/pm_view_slotbooking_approval'</script>")

def pm_slotbooking_check_out(request, id):
    slot_booking.objects.filter(id=id).update(check_out=datetime.datetime.now().strftime("%H:%M:%S"))
    return HttpResponse("<script>alert('Updated');window.location='/pm_view_slotbooking_approval'</script>")


def pm_slotbooking_reject(request,id):
    slot_booking.objects.filter(id=id).update(status="Rejected")
    return HttpResponse("<script>alert('Rejected');window.location='/pm_view_slotbooking_approval'</script>")

def pm_view_approved_slots(request):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")
    request.session['head'] = "APPROVED SLOTS"
    data=slot_booking.objects.filter(status='Approved')
    return render(request, 'view_aaproved_slot.html',{"view":data})

def pm_update_slot_status(request,id):
    if request.session['lin'] != "lg":
        return HttpResponse("<script>alert('Logout successfully');window.location='/'</script>")

    request.session['head'] = "UPDATE SLOT"
    return render(request, 'update_slot_status.html',{'id':id})

def pm_update_slot_status_post(request,id):

    status=request.POST['RadioGroup1']

    slot.objects.filter(id = id).update(status = status)

    return HttpResponse("<script>alert('Updated');window.location='/pm_view_approved_slots'</script>")
#---------------------------------------



def and_login(request):
    un=request.POST['username']
    ps=request.POST['password']
    res = login.objects.filter(username=un, password=ps, user_type="user")
    print(res,"sdfgn")
    if res.exists():
        res=res[0]
        print(res)
        return JsonResponse({"res": "true","lid":res.id})

    return JsonResponse({"status":"no"})


def and_register(request):
    name = request.POST['name']
    phone = request.POST['phone']
    place = request.POST['place']
    pin = request.POST['pin']
    post = request.POST['post']
    email = request.POST['email']
    password = request.POST['password']
    confirm_password = request.POST['co_password']

    print("nameeeeeeee",name)

    if password == confirm_password:

        obj1 = login()
        obj1.username = email
        obj1.password = password
        obj1.user_type = 'user'
        obj1.save()

        obj = user()
        obj.name = name
        obj.phone = phone
        obj.place = place
        obj.pin = pin
        obj.post = post
        obj.email = email
        obj.LOGIN = obj1
        obj.save()


        print(obj)


        return JsonResponse({"res":"true"})

def and_view_profile(request):
    lid=request.POST['lid']
    res = user.objects.get(LOGIN=lid)
    return JsonResponse({"status":"ok","name":res.name,
                                        "phone":res.phone,
                                        "email":res.email,
                                        "pin":res.pin,
                                        "post":res.post,
                                        "place":res.place,
                         })

def and_view_approved_parking_location(request):
    res = parking_manager.objects.filter(LOGIN__user_type="parking_manager")
    ar = []
    for i in res:
        ar.append(
            {
                "id": i.id,
                "name": i.name,
                "phone": i.phone,
                "place": i.place,
                "post": i.post,
                "pin": i.pin,
                "photo": i.photo,
                "proof": i.proof,
                "email": i.email,
                "latitude": i.latitude,
                "longitude": i.longitude,

            }
        )

    return JsonResponse({"status":"ok","message":ar})

def and_view_available_slot(request):
    pid=request.POST['pid']
    res = slot.objects.filter(PARKING_MANAGER=pid)
    ar=[]
    for i in  res:
        ar.append(
            {
                "id":i.id,
                "status":i.status,
                "slot_count":i.slot_count,
                "min_charge":i.min_charge,
                "date":i.date,


            }
        )


    return JsonResponse({"status":"ok","message":ar})

def and_book_slot(request):
    sid = request.POST['sid']
    lid = request.POST['lid']
    print(lid,"gggggggg")
    start_time =request.POST['start_time']
    end_time =request.POST['end_time']
    obj=slot_booking()
    obj.SLOT_id=sid
    obj.USER=user.objects.get(LOGIN=lid)
    obj.end_time=end_time
    obj.start_time=start_time
    obj.status='pending'
    obj.date=datetime.datetime.now().strftime("%Y-%m-%d")
    obj.save()
    return JsonResponse({"status":"ok"})

def and_view_booking_status(request):
    lid=request.POST['lid']
    res = slot_booking.objects.filter(USER__LOGIN=lid)
    ar=[]
    for i in  res:
        ar.append(
            {
                "id":i.id,
                "date":i.date,
                "status":i.status,
                "start_time":i.start_time,
                "end_time":i.end_time,
                "pid":i.SLOT.PARKING_MANAGER_id


            }
        )

    return JsonResponse({"status":"ok","message":ar})

def and_view_bill_and_pay(request):
    bid = request.POST['bid']
    res = bill.objects.filter(SLOT_BOOKING_id=bid)
    ar=[]
    for i in res:
        ar.append(
            {
                "id":i.id,
                "amount":i.amount,
                "date":i.date,
                "payment_date":i.payment_date,
                "payment_type":i.payment_type,
                "payment_status":i.payment_status,

            }
        )
    print(res)
    return JsonResponse({"status":"ok","message":ar})

def and_view_review(request):
    res = review.objects.all()
    ar = []
    for i in res:
        ar.append(
            {
                "id":i.id,
                "vreview":i.review,
                "date":i.date,
                "email":i.PARKING_MANAGER.email,
                "name":i.PARKING_MANAGER.name
            }
        )
    return JsonResponse({"status":"ok","message":ar})

def and_view_notification(request):
    notify = notification.objects.all()
    ar= []
    for i in notify:
        ar.append(
            {
                "id":i.id,
                "notifiaction":i.Notification,
                "date":i.date

            }
        )
    return JsonResponse({"status":"ok","message":ar})

def and_change_password(request):
    cupass = request.POST['cu_password']
    new_pass = request.POST['new_password']
    confirm_pass = request.POST['co_password']
    lid = request.POST['lid']
    res = login.objects.filter(password=cupass, id=lid)
    if res.exists():
        if new_pass == confirm_pass:
            login.objects.filter(id=lid).update(password=confirm_pass)
            return JsonResponse({"res":"changed"})
        return JsonResponse({"res":"mismatch"})

    return JsonResponse({"res":"ok"})

def and_view_parking_manager(request):
    res = parking_manager.objects.filter(LOGIN__user_type='parking_manager')
    ar = []
    for i in res:
        ar.append(
            {
                "id":i.id,
                "name":i.name,
                "phone":i.phone,
                "place":i.place,
                "post":i.post,
                "pin":i.pin,
                "latitude":i.latitude,
                "longitude":i.longitude,

            }
        )
    return JsonResponse({"status":"ok","message":ar})

def and_view_slot(request):
    res = slot.objects.all()
    ar = []
    for i in res:
        ar.append(
            {
                "id":i.id,
                "slot_count":i.slot_count,
                "status":i.status,
                "min_charge":i.min_charge,
                "date":i.date
            }
        )
    return JsonResponse({"status":"ok","message":ar})
def and_give_review(request):
    rev=request.POST['review']
    lid = request.POST['lid']
    pid = request.POST['pid']
    obj=review()
    obj.date = datetime.datetime.now().strftime("%Y-%m-%d")
    obj.review=rev
    obj.USER = user.objects.get(LOGIN=lid)
    obj.PARKING_MANAGER_id=pid
    obj.save()

    return JsonResponse({"res":"true"})



def and_send_comlaint(request):
    comp=request.POST['complaint']
    lid = request.POST['lid']
    obj=complaint()
    obj.date = datetime.datetime.now().strftime("%Y-%m-%d")
    obj.complaint=comp
    obj.USER = user.objects.get(LOGIN=lid)
    obj.reply="pending"
    obj.reply_date="pending"
    obj.save()
    return JsonResponse({"res":"true"})

def and_view_reply(request):
    lid = request.POST['lid']
    res = complaint.objects.filter(USER__LOGIN=lid)
    ar = []
    for i in res:
        ar.append(
            {
                "id":i.id,
                "complaint":i.complaint,
                "date":i.date,
                "reply":i.reply,
                "reply_date":i.reply_date
            }
        )
    return JsonResponse({"status":"ok","message":ar})

def make_payment(request):
    bid=request.POST['bid']
    amount=request.POST['amount']
    bill.objects.filter(id=bid).update(payment_date=datetime.datetime.now().strftime("%Y-%m-%d"),payment_type="online",payment_status="paid")
    return JsonResponse({"status": "ok"})






