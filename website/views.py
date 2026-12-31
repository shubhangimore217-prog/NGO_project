from django.shortcuts import render
from .models import Donation, Volunteer
from .models import ContactMessage
from django.db.models import Sum
from django.contrib.admin.views.decorators import staff_member_required 
from django.db.models.functions import TruncMonth
from .models import Volunteer, ContactMessage, Donation
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required



def home(request):
    return render(request, '2_home.html')

def about(request):
    return render(request, '3_about us.html')

def Vision(request):
    return render(request, '4_Vision & mission.html')

def team(request):
    return render(request, '5_Our team &trustees.html')

def activities(request):
    return render(request, '6_Our activities.html')

def projects(request):
    return render(request, '7_Project & initiatives.html')

def Upcoming_events(request):
    return render(request, '8_Upcoming events.html')

def gallery(request):
    return render(request, '9_Photo & video gallery.html')

def donate(request):
    if request.method == 'POST':
        Donation.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            amount=request.POST.get('amount')
        )

        return render(request, '10_Donate now.html', {
            'success': 'Thank You! Your Donation Details Saved Successfully.'
        })

    return render(request, '10_Donate now.html')

def volunteer(request):
    if request.method == 'POST':
        Volunteer.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            age=request.POST.get('age'),
            gender=request.POST.get('gender'),
            address=request.POST.get('address'),
            reason=request.POST.get('reason')
        )

        return render(request, '11_Volunteer registration.html', {
            'success': 'Registration Successful! Thank You for Joining Us.'
        })

    return render(request, '11_Volunteer registration.html')

def news(request):
    return render(request, '12_News & blog.html')

def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message')
        )

        return render(request, '13_Contact us.html', {
            'success': 'Your Message Sent Successfully!'
        })

    return render(request, '13_Contact us.html')

def certificate(request):
    return render(request, '14_Certificate & legal documents.html')

def privacy(request):
    return render(request, '15_Privacy policy.html')

def terms(request):
    return render(request, '16_Terms & conditions.html')


@staff_member_required(login_url='/admin/login/')
def dashboard(request):

    total_volunteers = Volunteer.objects.count()
    total_donations = Donation.objects.aggregate(
        total=Sum('amount')
    )['total'] or 0
    total_messages = ContactMessage.objects.count()

    # Monthly Donations
    monthly_data = Donation.objects.annotate(
        month=TruncMonth('created_at')
    ).values('month').annotate(
        total=Sum('amount')
    ).order_by('month')

    labels = []
    amounts = []

    for item in monthly_data:
        labels.append(item['month'].strftime('%b %Y'))
        amounts.append(float(item['total']))

    # Donation Search
    donation_search = request.GET.get('donation_search', '')
    donations = Donation.objects.all().order_by('-created_at')

    if donation_search:
        donations = donations.filter(
            Q(name__icontains=donation_search) |
            Q(email__icontains=donation_search) |
            Q(phone__icontains=donation_search)
        )

    # Volunteer Search
    volunteer_search = request.GET.get('volunteer_search', '')
    volunteers = Volunteer.objects.all().order_by('-created_at')

    if volunteer_search:
        volunteers = volunteers.filter(
            Q(name__icontains=volunteer_search) |
            Q(email__icontains=volunteer_search) |
            Q(phone__icontains=volunteer_search)
        )

    # Contact Message Search
    message_search = request.GET.get('message_search', '')
    messages = ContactMessage.objects.all().order_by('-created_at')

    if message_search:
        messages = messages.filter(
            Q(name__icontains=message_search) |
            Q(email__icontains=message_search) |
            Q(subject__icontains=message_search) |
            Q(message__icontains=message_search)
        )

    return render(request, 'dashboard.html', {
        'total_volunteers': total_volunteers,
        'total_donations': total_donations,
        'total_messages': total_messages,
        'months': labels,
        'amounts': amounts,
        'donations': donations,
        'donation_search': donation_search,
        'volunteers': volunteers,
        'volunteer_search': volunteer_search,
        'messages': messages,
        'message_search': message_search,
    })


# DONATIONS ADMIN PAGE
@staff_member_required(login_url='/admin/login/')
def donations_page(request):

    donation_search = request.GET.get('donation_search', '')

    donations = Donation.objects.all().order_by('-created_at')

    if donation_search:
        donations = donations.filter(
            Q(name__icontains=donation_search) |
            Q(email__icontains=donation_search) |
            Q(phone__icontains=donation_search)
        )

    return render(request, 'donations.html', {
        'donations': donations,
        'donation_search': donation_search,
    })

# EDIT DONATION
@staff_member_required(login_url='/admin/login/')
def edit_donation(request, id):
    donation = get_object_or_404(Donation, id=id)

    if request.method == 'POST':
        donation.name = request.POST.get('name')
        donation.email = request.POST.get('email')
        donation.phone = request.POST.get('phone')
        donation.amount = request.POST.get('amount')
        donation.save()
        return redirect('dashboard')

    return render(request, 'edit.html', {
        'item': donation,
        'type': 'donation'
    })


# EDIT VOLUNTEER
@staff_member_required(login_url='/admin/login/')
def edit_volunteer(request, id):
    volunteer = get_object_or_404(Volunteer, id=id)

    if request.method == 'POST':
        volunteer.name = request.POST.get('name')
        volunteer.email = request.POST.get('email')
        volunteer.phone = request.POST.get('phone')
        volunteer.age = request.POST.get('age')
        volunteer.gender = request.POST.get('gender')
        volunteer.address = request.POST.get('address')
        volunteer.reason = request.POST.get('reason')
        volunteer.save()
        return redirect('dashboard')

    return render(request, 'edit.html', {
        'item': volunteer,
        'type': 'volunteer'
    })


# EDIT CONTACT MESSAGE
@staff_member_required(login_url='/admin/login/')
def edit_message(request, id):
    msg = get_object_or_404(ContactMessage, id=id)

    if request.method == 'POST':
        msg.name = request.POST.get('name')
        msg.email = request.POST.get('email')
        msg.subject = request.POST.get('subject')
        msg.message = request.POST.get('message')
        msg.save()
        return redirect('dashboard')

    return render(request, 'edit.html', {
        'item': msg,
        'type': 'message'
    })

# DELETE DONATION
def delete_donation(request, id):
    donation = get_object_or_404(Donation, id=id)

    if request.method == 'POST':
        donation.delete()
        return redirect('dashboard')

    return render(request, 'delete_confirm.html', {'object': donation})



# DELETE VOLUNTEER
def delete_volunteer(request, id):
    volunteer = get_object_or_404(Volunteer, id=id)

    if request.method == 'POST':
        volunteer.delete()
        return redirect('dashboard')

    return render(request, 'delete_confirm.html', {'object': volunteer})




# DELETE CONTACT MESSAGE
def delete_message(request, id):
    msg = get_object_or_404(ContactMessage, id=id)

    if request.method == 'POST':
        msg.delete()
        return redirect('dashboard')

    return render(request, 'delete_confirm.html', {'object': msg})


def admin_login(request):

    if request.user.is_authenticated and request.user.is_staff:
        return redirect('home_page')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('home_page')

        else:
            return render(request, 'admin_login.html', {
                'error': 'Invalid Username or Password!'
            })

    return render(request, 'admin_login.html')

def admin_logout(request):
    logout(request)
    return redirect('home')