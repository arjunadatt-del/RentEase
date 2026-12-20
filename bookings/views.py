from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from accounts.decorators import role_required
from properties.models import Property
from .models import Booking, Feedback
from .forms import BookingForm, FeedbackForm


@login_required
@role_required('User')
def user_dashboard(request):
    bookings = Booking.objects.filter(
        user=request.user
    ).select_related('property')

    feedbacks_given = Feedback.objects.filter(
        user=request.user
    ).values_list('property_id', flat=True)

    context = {
        'bookings': bookings,
        'feedbacks_given': feedbacks_given
    }

    return render(request, 'user/dashboard.html', context)


@login_required
@role_required('User')
def book_property(request, pk):
    prop = get_object_or_404(
        Property,
        pk=pk,
        is_verified=True,
        status='Available'
    )

    form = BookingForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        booking = form.save(commit=False)
        booking.user = request.user
        booking.property = prop
        booking.save()

        messages.success(request, "Booking request submitted!")
        return redirect('user_dashboard')

    return render(request, 'user/book_property.html', {
        'form': form,
        'prop': prop
    })


@login_required
@role_required('User')
def cancel_booking(request, pk):
    booking = get_object_or_404(
        Booking,
        pk=pk,
        user=request.user,
        status='Pending'
    )

    booking.status = 'Cancelled'
    booking.save()

    messages.success(request, "Booking cancelled.")
    return redirect('user_dashboard')


@login_required
@role_required('User')
def submit_feedback(request, property_pk):
    prop = get_object_or_404(Property, pk=property_pk)

    has_booking = Booking.objects.filter(
        user=request.user,
        property=prop,
        status='Confirmed'
    ).exists()

    if not has_booking:
        messages.error(
            request,
            "You can only review properties you have rented."
        )
        return redirect('user_dashboard')

    form = FeedbackForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        fb = form.save(commit=False)
        fb.user = request.user
        fb.property = prop
        fb.save()

        messages.success(request, "Thank you for your feedback!")
        return redirect('user_dashboard')

    return render(request, 'user/feedback_form.html', {
        'form': form,
        'prop': prop
    })

# Create your views here.
