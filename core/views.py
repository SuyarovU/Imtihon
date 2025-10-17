from django.shortcuts import render, redirect
from .forms import CreateForm
from .models import Movie
# Create your views here.
def index(request):
    filmlar = Movie.objects.all()
    print("<Filmlar ro'yxati>")
    print(filmlar)
    return render(request, 'core/index.html', {'filmlar': filmlar})


def create(request):
    form = CreateForm()
    if request.method=='POST':
        form = CreateForm(request.POST)
        print("postga tushdi")
        if form.is_valid():
            print("Valid ekan")
            print(form)
            form.save()
            print("Saqlandi!")
            return render(request, 'core/index.html', {'form': form})
    print('Form valid emas!')
    return render(request, 'core/create.html', {'form': form})


def read_one(request, pk):
    print("Read one ishladi olishdan oldin")
    film = Movie.objects.get(id = pk)
    print("Read one ishladi")
    return render(request, 'core/read_one.html', {'film': film})

def delete(request, pk):
    film = Movie.objects.get(id = pk)
    film.delete()
    print("Film o'chirildi!")
    return redirect('index')

def update(request, pk):
    film = Movie.objects.get(id = pk)
    if request.method == "POST":
        form = CreateForm(request.POST, instance=True)
        form.save()
        return redirect('index')
    return render(request, 'core/update.html', {"film":film})


