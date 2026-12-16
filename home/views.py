from django.shortcuts import render,redirect,HttpResponse
from .models import Registration
from random import randint
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.
def register(request):
    if request.method=="POST":
        name=request.POST.get("name")
        mobile=request.POST.get("mobile")
        mail=request.POST.get("mail")
        # print(name,mobile,mail)
        Registration.objects.create(name=name,phone=mobile,email=mail)
        return redirect("login")
    return render(request,"register.html")
def login(request):
    otp=None
    data=None
    if request.method=="POST":
        num=request.POST.get('num')
        if not num:
            return render(request,"login.html")
        try:
            data=Registration.objects.get(phone=num)
        except:
            # pass
            return render(request,"login.html",{"error":"Invalid logn-This phone number is not registered"})
        else:
            otp=randint(100000,999999)
            request.session["otp"]=otp
            request.session.set_expiry(300)
        if data:
            receiver_mail=data.email
            sender_mail=settings.EMAIL_HOST_USER
            subject="This is one time password for your login"
            body=f'''
            Hi {data.name},
            Please use the follow one time password (OTP) is {otp}
            regards,
            Surveys
'''
            send_mail(subject,body,sender_mail,[receiver_mail],fail_silently=True)
            return redirect("validate") 
    return render(request,"login.html")
# def otp_verification(request):
#     if request.method=="POST":
#         num1=int(request.POST.get('num1'))
#         num2=int(request.POST.get('num2'))
#         otp=int(request.session.get('otp'))
#         if num1==num2:
#             if otp==num1:
#                 print(otp,num1,num2)
#                 return HttpResponse("login sucessfull")
#             else:
#                 pass
#         else:
#             #error
#             pass
#     return render(request,"validate.html")
def otp_verification(request):
    if request.method == "POST":
        entered_otp = request.POST.get('otp')
        generated_otp = request.session.get('otp')
        if generated_otp and entered_otp == str(generated_otp):
            return HttpResponse("Login Successful")
        else:
            return HttpResponse("Invalid OTP")
    return render(request, "validate.html")