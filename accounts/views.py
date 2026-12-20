from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import login as auth_login
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm,MessageForm
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .models import User,Message,Notification

def home(request):
    return render(request, 'accounts/home.html')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            auth_login(request,form.get_user())
            messages.success(request,'Login successfull')
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request,'accounts/login.html',{'form':form})    

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request,'Registration successfull')
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request,'accounts/register.html',{'form':form})


def logout_view(request):
    logout(request)
    messages.success(request,'You have been logged out successfully')
    return redirect('home')        

@login_required
def dashboard(request):
    if request.user.is_superuser or request.user.role == 'Admin':
        return redirect('admin_dashboard')

    role = request.user.role

    if role == 'Owner':
        return redirect('owner_dashboard')

    elif role == 'Broker':
        return redirect('broker_dashboard')

    else:
        return redirect('user_dashboard')

@login_required
def inbox(request):
    received = Message.objects.filter(receiver= request.user)
    sent =Message.objects.filter(sender = request.user)

    return render(request,'accounts/inbox.html',{
        'received':received,
        'sent':sent,
    })

@login_required
def send_message(request, receiver_id=None):
    receiver = get_object_or_404(User, pk=receiver_id) if receiver_id else None

    form = MessageForm(request.POST or None, initial={'receiver': receiver})

    if request.method == 'POST' and form.is_valid():
        msg = form.save(commit=False)
        msg.sender = request.user
        msg.save()

        messages.success(request, "Message sent.")
        return redirect('inbox')

    return render(request, 'accounts/send_message.html', {
        'form': form,
        'receiver': receiver,
    })

@login_required
def message_detail(request, pk):
    msg = get_object_or_404(
        Message.objects.filter(sender=request.user) |
        Message.objects.filter(receiver=request.user),
        pk=pk
    )

    if msg.receiver == request.user:
        msg.is_read = True
        msg.save()

    return render(request, 'accounts/message_detail.html', {'msg': msg})

@login_required
def notifications(request):
    notifs = request.user.notifications.all()

    notifs.filter(is_read=False).update(is_read=True)

    return render(request, 'accounts/notifications.html', {
        'notifs': notifs,
    })

# Create your views here.
