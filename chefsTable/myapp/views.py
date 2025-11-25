from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from datetime import datetime
from myapp.forms import InputForm, LogForm 
from .models import Menu


# Create your views here.



def form_view(request):
    form = LogForm()  #InputForm()
    context = {"form": form}
    if request.method == 'POST':
        form = LogForm(request.POST)
        if form.is_valid():
            form.save()
    return render(request, "home.html", context) 

def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

# def home(request):
#     path = request.path
#     address = request.META['REMOTE_ADDR']
#     scheme = request.scheme
#     method = request.method
#     user_agent = request.META['HTTP_USER_AGENT']
#     path_info = request.path_info

#     response = HttpResponse()
#     response.headers['age'] = 20

#     msg = f"""<br>
#         <br>Path: {path}
#         <br>Address: {address}
#         <br>Scheme: {scheme}
#         <br>Method: {method}
#         <br>User agent: {user_agent}
#         <br>Path info: {path_info}
#         <br>Age: {response.headers}
#     """

#     return HttpResponse(msg, content_type="text/html", charset='utf-8')

def display_date(request):
    date_joined = datetime.today().year
    return HttpResponse(f'You joined as a member on {date_joined}')

def menu(request):
    #text = """<h1 style="color: #F4CE14;"> This is Little Lemon again<h1>"""
    menu_content = {
        'mains': [
            {'name': "falafel", 'price': "12"},
            {'name': "shwarma", 'price': "15"},
            {'name': "gyro", 'price': "10"},
        ]
    }
    #return HttpResponse(text)
    return render(request, "menu.html", menu_content)

def menu_by_id(request):
    newmenu = Menu.objects.all()
    newmenu_dict = {'menu': newmenu}
    return render(request, 'menu_cards.html', newmenu_dict)

def menuitems(request, dish):
    items = {
        'pasta': 'Pasta is a type of noodle',
        'falafel': 'Falafel is a deep fried patty',
        'cheesecake':  'Cheesecake is a dessert'
    }

    description = items[dish]
    return HttpResponse(f'<h2>{dish} </h2>' + description)

def homepage(request):
    if request.method == 'POST':
        form = DemoForm(request.POST)
        if form.is_valid():
            # Process form data here
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            return HttpResponse(f"<h2>Thanks {name}!</h2><p>We received your message.</p>")
    else:
        form = DemoForm()

    return render(request, 'homepage.html', {'form': form})

def handler404(request, exception):
    return HttpResponse("404:  Page Not Found")

# def about(request):
#     about_content = {'about': "Based in Chicago, Little Lemon is a fantastic restaurant"}
#     return render(request, 'about.html', about_content)