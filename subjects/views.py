from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from organization.models import Organization
from .models import Subject
from .forms import SubjectForm


@login_required
def add_subject(request):

    # Prevent superuser from adding subjects
    if request.user.is_superuser:
        return render(
            request,
            "subjects/add_subjects.html",
            {
                "error": "Login using an Organization account to add subjects."
            }
        )

    # Get organization
    try:
        org = Organization.objects.get(
            user=request.user
        )

    except Organization.DoesNotExist:
        return render(
            request,
            "subjects/add_subjects.html",
            {
                "error": "No organization linked with this account."
            }
        )

    # Handle form submission
    if request.method == "POST":

        print("POST RECEIVED")

        form = SubjectForm(request.POST)

        if form.is_valid():

            print("FORM VALID")

            subject = form.save(commit=False)

            subject.organization = org

            count = Subject.objects.count() + 1

            subject.trustx_subject_id = (
                f"SUB-{count:06d}"
            )

            subject.save()

            print("SUBJECT SAVED")

            return redirect("subject_list")

        else:

            print("FORM ERRORS:")
            print(form.errors)

    else:

        form = SubjectForm()

    return render(
        request,
        "subjects/add_subjects.html",
        {
            "form": form
        }
    )


@login_required
def subject_list(request):

    if request.user.is_superuser:

        subjects = Subject.objects.all()

    else:

        try:

            org = Organization.objects.get(
                user=request.user
            )

            subjects = Subject.objects.filter(
                organization=org
            )

        except Organization.DoesNotExist:

            subjects = Subject.objects.none()

    return render(
        request,
        "subjects/subject_list.html",
        {
            "subjects": subjects
        }
    )