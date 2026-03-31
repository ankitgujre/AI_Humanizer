from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm, HumanizerForm
from .models import HumanizedText
from .utils import perform_humanization

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'humanizer/home.html')

def about(request):
    return render(request, 'humanizer/about.html')

def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
        
    return render(request, 'humanizer/register.html', {'form': form})

@login_required
def dashboard(request):
    conversions = request.user.conversions.all()
    total_conversions = conversions.count()
    recent_conversions = conversions[:5]
    
    context = {
        'total_conversions': total_conversions,
        'recent_conversions': recent_conversions,
    }
    return render(request, 'humanizer/dashboard.html', context)

@login_required
def humanizer(request):
    result = None
    original = None
    
    if request.method == 'POST':
        form = HumanizerForm(request.POST)
        if form.is_valid():
            conversion = form.save(commit=False)
            conversion.user = request.user
            
            # Perform humanization logic
            original = conversion.original_text
            conversion.humanized_text = perform_humanization(
                original, 
                tone=conversion.tone, 
                length_type=conversion.length_type
            )
            
            conversion.save()
            result = conversion
            messages.success(request, 'Text humanized successfully!')
    else:
        form = HumanizerForm()
        
    return render(request, 'humanizer/humanizer.html', {'form': form, 'result': result})

@login_required
def history(request):
    conversions = request.user.conversions.all()
    return render(request, 'humanizer/history.html', {'conversions': conversions})

@login_required
def delete_history(request, pk):
    item = get_object_or_404(HumanizedText, pk=pk, user=request.user)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'History item deleted.')
        return redirect('history')
    return render(request, 'humanizer/confirm_delete.html', {'item': item})

@login_required
def clear_history(request):
    if request.method == 'POST':
        request.user.conversions.all().delete()
        messages.success(request, 'All history cleared.')
        return redirect('history')
    return render(request, 'humanizer/clear_history.html')

@login_required
def profile(request):
    return render(request, 'humanizer/profile.html')
