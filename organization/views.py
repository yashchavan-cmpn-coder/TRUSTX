from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Organization
from .forms import OrganizationRegisterForm


# register function
def organization_register(request):
    if request.method == 'POST':
        form = OrganizationRegisterForm(request.POST)

        if form.is_valid():
            # 1. create user
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            if User.objects.filter(username=username).exists():
                return render(request, 'organization/register.html', {
                    'form': form,
                    'error': 'Username already exists'
                })

            user = User.objects.create_user(
                username=username,
                password=password
            )

            # 2. create organization
            org = form.save(commit=False)
            org.user = user
            org.status = 'Pending'
            org.save()

            return redirect('organization_register')

    else:
        form = OrganizationRegisterForm()

    return render(request, 'organization/register.html', {'form': form})



from django.contrib.auth.decorators import login_required

@login_required
def org_dashboard(request):
    org = Organization.objects.get(user=request.user)
    return render(request, 'organization/dashboard.html', {'org': org})