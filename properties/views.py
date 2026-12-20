from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg
from accounts.decorators import role_required
from accounts.models import User
from bookings.models import Booking, Feedback
from .models import Property
from .forms import PropertyForm


# ADMIN

@login_required
@role_required('Admin')
def admin_dashboard(request):
    context = {
        'total_users': User.objects.count(),
        'total_properties': Property.objects.count(),
        'pending_properties': Property.objects.filter(is_verified=False).count(),
        'total_bookings': Booking.objects.count(),
        'pending_brokers': User.objects.filter(
            role='Broker', is_approved=False
        ).count(),
        'recent_properties': Property.objects.order_by('-created_at')[:5],
        'recent_bookings': Booking.objects.order_by('-created_at')[:5],
    }
    return render(request, 'admin/dashboard.html', context)


@login_required
@role_required('Admin')
def admin_users(request):
    users = User.objects.all().order_by('role', 'username')
    return render(request, 'admin/users.html', {'users': users})


@login_required
@role_required('Admin')
def admin_approve_broker(request, pk):
    user = get_object_or_404(User, pk=pk, role='Broker')
    user.is_approved = True
    user.save()
    messages.success(request, f"Broker '{user.username}' approved.")
    return redirect('admin_users')


@login_required
@role_required('Admin')
def admin_delete_user(request, pk):
    user = get_object_or_404(User, pk=pk)
    user.delete()
    messages.success(request, "User deleted.")
    return redirect('admin_users')


@login_required
@role_required('Admin')
def admin_properties(request):
    props = Property.objects.select_related(
        'owner', 'broker'
    ).order_by('-created_at')
    return render(request, 'admin/properties.html', {'props': props})


@login_required
@role_required('Admin')
def admin_verify_property(request, pk):
    prop = get_object_or_404(Property, pk=pk)
    prop.is_verified = True
    prop.status = 'Available'
    prop.save()
    messages.success(request, f"Property '{prop.title}' verified.")
    return redirect('admin_properties')


@login_required
@role_required('Admin')
def admin_delete_property(request, pk):
    prop = get_object_or_404(Property, pk=pk)
    prop.delete()
    messages.success(request, "Property deleted.")
    return redirect('admin_properties')


# OWNER

@login_required
@role_required('Owner')
def owner_dashboard(request):
    props = Property.objects.filter(owner=request.user)
    pending_bookings = Booking.objects.filter(
        property__owner=request.user, status='Pending'
    )
    context = {
        'props': props,
        'pending_bookings': pending_bookings
    }
    return render(request, 'owner/dashboard.html', context)


@login_required
@role_required('Owner')
def owner_add_property(request):
    form = PropertyForm(request.POST or None, request.FILES or None)

    if request.method == 'POST' and form.is_valid():
        prop = form.save(commit=False)
        prop.owner = request.user
        prop.save()
        messages.success(request, "Property submitted for verification.")
        return redirect('owner_dashboard')

    return render(request, 'owner/property_form.html', {
        'form': form, 'action': 'Add'
    })


@login_required
@role_required('Owner')
def owner_edit_property(request, pk):
    prop = get_object_or_404(
        Property, pk=pk, owner=request.user
    )
    form = PropertyForm(
        request.POST or None,
        request.FILES or None,
        instance=prop
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Property updated.")
        return redirect('owner_dashboard')

    return render(request, 'owner/property_form.html', {
        'form': form, 'action': 'Edit'
    })


@login_required
@role_required('Owner')
def owner_delete_property(request, pk):
    prop = get_object_or_404(
        Property, pk=pk, owner=request.user
    )
    prop.delete()
    messages.success(request, "Property deleted.")
    return redirect('owner_dashboard')


@login_required
@role_required('Owner')
def owner_bookings(request):
    bookings = Booking.objects.filter(
        property__owner=request.user
    ).select_related('property', 'user')

    return render(request, 'owner/bookings.html', {
        'bookings': bookings
    })


@login_required
@role_required('Owner')
def owner_booking_action(request, pk, action):
    booking = get_object_or_404(
        Booking, pk=pk, property__owner=request.user
    )

    if action == 'confirm':
        booking.status = 'Confirmed'
        booking.property.status = 'Rented'
        booking.property.save()

    elif action == 'cancel':
        booking.status = 'Cancelled'
        booking.property.status = 'Available'
        booking.property.save()

    booking.save()
    messages.success(request, f"Booking {booking.status}.")
    return redirect('owner_bookings')


# BROKER

@login_required
@role_required('Broker')
def broker_dashboard(request):
    managed = Property.objects.filter(broker=request.user)
    unverified = Property.objects.filter(
        is_verified=False
    ).exclude(broker=request.user)

    from bookings.models import BrokerCommission

    commissions = BrokerCommission.objects.filter(
        broker=request.user
    )

    context = {
        'managed': managed,
        'unverified': unverified,
        'commissions': commissions
    }
    return render(request, 'broker/dashboard.html', context)


@login_required
@role_required('Broker')
def broker_verify_property(request, pk):
    prop = get_object_or_404(Property, pk=pk)
    prop.is_verified = True
    prop.status = 'Available'
    prop.broker = request.user
    prop.save()
    messages.success(
        request,
        f"Property '{prop.title}' verified and assigned to you."
    )
    return redirect('broker_dashboard')


@login_required
@role_required('Broker')
def broker_commissions(request):
    from bookings.models import BrokerCommission

    commissions = BrokerCommission.objects.filter(
        broker=request.user
    ).select_related('booking')

    return render(request, 'broker/commissions.html', {
        'commissions': commissions
    })


@login_required
@role_required('Broker')
def broker_mark_paid(request, pk):
    from bookings.models import BrokerCommission

    comm = get_object_or_404(
        BrokerCommission, pk=pk, broker=request.user
    )
    comm.status = 'Paid'
    comm.save()
    messages.success(request, "Commission marked as paid.")
    return redirect('broker_commissions')


# PUBLIC PROPERTY PAGES

def property_list(request):
    qs = Property.objects.filter(
        is_verified=True,
        status='Available'
    )

    q = request.GET.get('q', '')
    min_rent = request.GET.get('min_rent', '')
    max_rent = request.GET.get('max_rent', '')
    ptype = request.GET.get('type', '')

    if q:
        qs = qs.filter(
            Q(location__icontains=q) |
            Q(title__icontains=q)
        )

    if min_rent:
        qs = qs.filter(rent__gte=min_rent)

    if max_rent:
        qs = qs.filter(rent__lte=max_rent)

    if ptype:
        qs = qs.filter(property_type=ptype)

    context = {
        'props': qs,
        'q': q,
        'min_rent': min_rent,
        'max_rent': max_rent,
        'ptype': ptype,
        'types': Property.TYPE_CHOICES,
    }

    return render(request, 'user/property_list.html', context)


def property_detail(request, pk):
    prop = get_object_or_404(Property, pk=pk)

    feedbacks = Feedback.objects.filter(
        property=prop
    ).select_related('user')

    avg_rating = feedbacks.aggregate(
        avg=Avg('rating')
    )['avg']

    return render(request, 'user/property_detail.html', {
        'prop': prop,
        'feedbacks': feedbacks,
        'avg_rating': avg_rating
    })

# Create your views here.
