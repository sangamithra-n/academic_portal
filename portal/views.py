from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import AcademicRequest
from .forms import AcademicRequestForm


# -------------------------
# ROLE DETECTION FUNCTION
# -------------------------
def user_role(user):
    groups = user.groups.values_list('name', flat=True)

    if 'Student' in groups:
        return 'Student'
    elif 'ClassMam' in groups:
        return 'ClassMam'
    elif 'Office' in groups:
        return 'Office'
    return None


# -------------------------
# DASHBOARD (ROLE BASED)
# -------------------------
@login_required
def dashboard(request):
    role = user_role(request.user)

    if role == 'Student':
        requests = AcademicRequest.objects.filter(student=request.user)
        return render(request, 'student_dashboard.html', {'requests': requests})

    elif role == 'ClassMam':
        requests = AcademicRequest.objects.filter(status='Submitted')
        return render(request, 'mam_dashboard.html', {'requests': requests})

    elif role == 'Office':
        requests = AcademicRequest.objects.filter(status='Approved by Mam')
        return render(request, 'office_dashboard.html', {'requests': requests})

    # 🚨 IMPORTANT: Do NOT redirect to login here
    # Instead show message
    return render(request, 'error.html', {'message': 'User has no role assigned'})


# -------------------------
# STUDENT REQUEST FORM
# -------------------------
@login_required
def request_form(request):
    if user_role(request.user) != 'Student':
        return redirect('dashboard')

    if request.method == 'POST':
        form = AcademicRequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.student = request.user
            req.status = 'Submitted'
            req.save()
            return redirect('dashboard')
    else:
        form = AcademicRequestForm()

    return render(request, 'request_form.html', {'form': form})


# -------------------------
# CLASS MAM APPROVE
# -------------------------
@login_required
def approve_request(request, pk):
    if user_role(request.user) != 'ClassMam':
        return redirect('dashboard')

    req = get_object_or_404(AcademicRequest, pk=pk)
    req.status = 'Approved by Mam'
    req.save()
    return redirect('dashboard')


# -------------------------
# CLASS MAM REJECT
# -------------------------
@login_required
def reject_request(request, pk):
    if user_role(request.user) != 'ClassMam':
        return redirect('dashboard')

    req = get_object_or_404(AcademicRequest, pk=pk)
    req.status = 'Rejected'
    req.save()
    return redirect('dashboard')


# -------------------------
# OFFICE UPLOAD FILE
# -------------------------
@login_required
def upload_file(request, pk):
    if user_role(request.user) != 'Office':
        return redirect('dashboard')

    req = get_object_or_404(AcademicRequest, pk=pk)

    if request.method == 'POST':
        req.approved_file = request.FILES['file']
        req.status = 'Completed'
        req.save()
        return redirect('dashboard')

    return render(request, 'upload_file.html', {'request_obj': req})