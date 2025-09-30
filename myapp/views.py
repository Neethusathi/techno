from django.shortcuts import render,redirect

from myapp.models import bookDB,userDB

# Create your views here.
def dashboard(request):
    return render(request,'dashboard.html')

def save_book(request):
    if request.method=="POST":
        book_title=request.POST.get("tname")
        book_aut=request.POST.get("author")
        book_date=request.POST.get("date")
        book_des=request.POST.get("des")
        obj=bookDB(title=book_title,author=book_aut,date=book_date,des=book_des)
        obj.save()
        return redirect(dashboard)
def display_book(request):
    book=bookDB.objects.all()
    return render(request,"display.html",{'book':book})

def book_delete(request,bi):
    book=bookDB.objects.get(id=bi)
    book.delete()
    return redirect(display_book)
def edit_book(request,bi):
    book=bookDB.objects.get(id=bi)
    return render(request,"edit.html",{'book':book})
def update_book(request,si):
    if request.method == "POST":
        book_title = request.POST.get("tname")
        book_aut = request.POST.get("author")
        book_date = request.POST.get("date")
        book_des = request.POST.get("des")
        bookDB.objects.filter(id=si).update(title=book_title, author=book_aut, date=book_date, des=book_des)
        return redirect(display_book)
def user_login(request):
    return render(request,"login.html")
#
def signup(request):
    if request.method == "POST":
        username = request.POST.get("user")
        upsd = request.POST.get("password")
        email = request.POST.get("email")

        obj = userDB(uname=username, u_password=upsd, email_address=email)

        if userDB.objects.filter(uname=username).exists():
            return redirect(user_login)

        elif userDB.objects.filter(email_address=email).exists():
            return redirect(user_login)

        else:
            obj.save()
            return redirect(user_login)


    return redirect(user_login)  





def login(request):
    if request.method == "POST":
        un = request.POST.get("username")
        pswd = request.POST.get("password")
        try:
            user = userDB.objects.get(uname=un)
            if user.u_password == pswd:
                request.session['uname'] = un
                request.session['u_password'] = pswd

                return redirect(dashboard)
            else:

                return redirect(user_login)
        except userDB.DoesNotExist:

            return redirect(user_login)
    else:
        return redirect(user_login)
def user_logout(request):
   return redirect(signup)