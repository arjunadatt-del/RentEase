import csv
from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from accounts.decorators import role_required
from accounts.models import User
from properties.models import Property
from bookings.models import Booking, Feedback, BrokerCommission


def _csv_response(filename):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response


@login_required
@role_required('Admin', 'Broker', 'Owner')
def property_listing_report(request):
    props = Property.objects.select_related(
        'owner', 'broker'
    ).order_by('-created_at')

    if request.user.role == 'Owner':
        props = props.filter(owner=request.user)

    if request.GET.get('export') == 'csv':
        resp = _csv_response('property_listing_report.csv')
        w = csv.writer(resp)
        w.writerow([
            'Property ID', 'Title', 'Owner', 'Location',
            'Rent', 'Status', 'Date Listed'
        ])
        for p in props:
            w.writerow([
                p.pk, p.title, p.owner.username, p.location,
                p.rent, p.status, p.created_at.date()
            ])
        return resp

    return render(request, 'reports/property_listing.html', {'props': props})


@login_required
@role_required('Admin', 'Broker')
def broker_commission_report(request):
    comms = BrokerCommission.objects.select_related(
        'broker', 'booking__property'
    ).order_by('-commission_date')

    if request.user.role == 'Broker':
        comms = comms.filter(broker=request.user)

    if request.GET.get('export') == 'csv':
        resp = _csv_response('broker_commission_report.csv')
        w = csv.writer(resp)
        w.writerow([
            'Commission ID', 'Broker', 'Booking ID',
            'Amount', 'Date', 'Status'
        ])
        for c in comms:
            w.writerow([
                c.pk, c.broker.username, c.booking.pk,
                c.commission_amount, c.commission_date, c.status
            ])
        return resp

    return render(request, 'reports/broker_commission.html', {'comms': comms})


@login_required
@role_required('Admin', 'Owner')
def user_booking_report(request):
    bookings = Booking.objects.select_related(
        'user', 'property', 'property__owner'
    ).order_by('-created_at')

    if request.user.role == 'Owner':
        bookings = bookings.filter(property__owner=request.user)

    if request.GET.get('export') == 'csv':
        resp = _csv_response('user_booking_report.csv')
        w = csv.writer(resp)
        w.writerow([
            'Booking ID', 'User', 'Property', 'Rent/mo',
            'Start', 'End', 'Status'
        ])
        for b in bookings:
            w.writerow([
                b.pk, b.user.username, b.property.title,
                b.property.rent, b.start_date, b.end_date, b.status
            ])
        return resp

    return render(request, 'reports/user_booking.html', {'bookings': bookings})


@login_required
@role_required('Admin', 'Owner', 'Broker')
def feedback_rating_report(request):
    feedbacks = Feedback.objects.select_related(
        'user', 'property'
    ).order_by('-created_at')

    if request.user.role == 'Owner':
        feedbacks = feedbacks.filter(property__owner=request.user)

    if request.GET.get('export') == 'csv':
        resp = _csv_response('feedback_rating_report.csv')
        w = csv.writer(resp)
        w.writerow([
            'Feedback ID', 'User', 'Property',
            'Rating', 'Comment', 'Date'
        ])
        for f in feedbacks:
            w.writerow([
                f.pk, f.user.username, f.property.title,
                f.rating, f.comment, f.created_at.date()
            ])
        return resp

    return render(request, 'reports/feedback_rating.html', {
        'feedbacks': feedbacks
    })


@login_required
@role_required('Admin')
def system_activity_report(request):
    context = {
        'total_users': User.objects.count(),
        'total_properties': Property.objects.count(),
        'total_bookings': Booking.objects.count(),
        'total_feedback': Feedback.objects.count(),
        'confirmed_bookings': Booking.objects.filter(
            status='Confirmed'
        ).count(),
        'available_properties': Property.objects.filter(
            status='Available'
        ).count(),
        'users_by_role': User.objects.values('role').annotate(
            count=Count('id')
        ),
    }

    if request.GET.get('export') == 'csv':
        resp = _csv_response('system_activity_report.csv')
        w = csv.writer(resp)
        w.writerow(['Metric', 'Value'])

        for key, val in context.items():
            if not hasattr(val, '__iter__') or isinstance(val, str):
                w.writerow([key.replace('_', ' ').title(), val])

        return resp

    return render(request, 'reports/system_activity.html', context)


@login_required
@role_required('Admin', 'Owner')
def owner_income_report(request):
    bookings = Booking.objects.filter(
        status='Confirmed'
    ).select_related('property', 'property__owner')

    if request.user.role == 'Owner':
        bookings = bookings.filter(property__owner=request.user)

    rows = []

    for b in bookings:
        rows.append({
            'owner': b.property.owner.username,
            'property_id': b.property.pk,
            'property': b.property.title,
            'monthly_rent': b.property.rent,
            'start': b.start_date,
            'end': b.end_date,
            'total': b.total_rent(),
        })

    if request.GET.get('export') == 'csv':
        resp = _csv_response('owner_income_report.csv')
        w = csv.writer(resp)
        w.writerow([
            'Owner', 'Property ID', 'Property',
            'Monthly Rent', 'Start', 'End', 'Total Income'
        ])

        for r in rows:
            w.writerow([
                r['owner'], r['property_id'], r['property'],
                r['monthly_rent'], r['start'], r['end'], r['total']
            ])

        return resp

    return render(request, 'reports/owner_income.html', {'rows': rows})

# Create your views here.
