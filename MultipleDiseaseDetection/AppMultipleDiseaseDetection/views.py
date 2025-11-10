from django.shortcuts import render,redirect
from .models import*
from django.contrib import messages
from django.contrib.sessions.models import Session
# User Views

# Create your views here.
def Home(request):
	return render(request,"Home.html",{})

def Base(request):
	return render(request,"Base.html",{})


def User_Login(request):
	if request.method == "POST":
		C_name = request.POST['username']
		C_password = request.POST['password']
		if loggedin.objects.filter(Username=C_name, Password=C_password).exists():
			users = loggedin.objects.all().filter(Username=C_name, Password=C_password)
			messages.info(request,C_name+ ' logged in')
			request.session['UserId'] = users[0].id
			request.session['type_id'] = 'User'
			request.session['UserType'] = C_name
			request.session['login'] = "Yes"
			return redirect("/")
		else:
			messages.error(request, 'Please Register')
			return redirect("/User_Registration")
	else:
		return render(request,'User_Login.html',{})
	return render(request,'User_Login.html',{})



def Admin_Login(request):
	if request.method == "POST":
		A_username = request.POST['username']
		A_password = request.POST['password']
		if AdminDetails.objects.filter(Username = A_username,Password = A_password).exists():
			ad = AdminDetails.objects.get(Username=A_username, Password=A_password)
			messages.info(request,'Your login is Sucessfull')
			request.session['type_id'] = 'Admin'
			request.session['UserType'] = "Admin"
			request.session['login'] = "Yes"
			return redirect("/")
		else:
			messages.error(request, 'Error wrong username/password')
			return redirect("/")
	else:
		return render(request,'Admin_Login.html',{})

def User_Registration(request):
	if request.method == "POST":
		Name = request.POST['Name']
		Phone = request.POST['Phone']
		Email = request.POST['Email']
		Address = request.POST['Address']
		State =request.POST['State']
		City = request.POST['City']
		Username = request.POST['Username']
		Password = request.POST['Password']
		if  loggedin.objects.filter(Email = Email ,Username = Username).exists():
			myObjects = loggedin.objects.all().filter(Email = Email ,Username = Username)
			name = myObjects[0].Username
			messages.error(request,'Already Registered Please Login')
			return render(request,'login.html',{})
		else:
			Data = loggedin(Name=Name,Phone=Phone,Email=Email,Username=Username,Password=Password,Address = Address,State = State,City = City)
			Data.save()
			messages.info(request,'Registered Sucessfully')
			return redirect("/User_Login/")
	else:
		return render(request, 'User_Registration.html', {})
	



def Logout(request):
	Session.objects.all().delete()
	return redirect("/")

def view_users(request):
	data = loggedin.objects.all()
	return render(request,"view_users.html",{'data':data})

def view_feedback(request):
	return render(request,"view_feedback.html",{})

def view_hospitals(request):
	return render(request,"view_hospitals.html",{})

def give_feedback(request):
	return render(request,"give_feedback.html",{})

def hospitals(request):
	if request.method == 'POST':
		hospital_name = request.POST.get('hospital_name')
		contact_number = request.POST.get('contact_number')
		emergency_contact = request.POST.get('emergency_contact')
		address = request.POST.get('address')
		area = request.POST.get('Area')
		city = request.POST.get('City')
		state = request.POST.get('State')
		specialties = request.POST.get('specialties')
		website = request.POST.get('website')
		hospital = Hospitals_Data(
            hospital_name=hospital_name,
            contact_number=contact_number,
            emergency_contact=emergency_contact,
            address=address,
            Area=area,
            City=city,
            State=state,
            specialties=specialties,
            website=website)
		hospital.save()
		return redirect('/hospitals')
	else:
		data = Hospitals_Data.objects.all()
		return render(request,"hospitals.html",{'data':data})

def prediction(request):
	return render(request,"prediction.html",{})

def chatbot(request):
	return render(request,"chatbot.html",{})


def liver(request):
	return render(request,"liver.html",{})


def heart(request):
	return render(request,"heart.html",{})

def diabetes(request):
	return render(request,"diabetes.html",{})