from django.shortcuts import render, redirect
from .forms import NameForm
from .models import UserName

def index(request):
    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = NameForm()

    # Получаем последнее сохранённое имя (самое новое)
    last_name = UserName.objects.order_by('-id').first()

    context = {
        'form': form,
        'last_name': last_name
    }
    return render(request, 'greet_app/index.html', context)
