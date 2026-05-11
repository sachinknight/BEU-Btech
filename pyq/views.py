from django.shortcuts import render, get_object_or_404
from .models import *


def pyq_home(request):

    branches = Branch.objects.all()

    return render(
        request,
        'pyq/pyq_home.html',
        {'branches': branches}
    )


def semester_list(request, branch_name):
     

    branch = get_object_or_404(
        Branch,
        name=branch_name
    )

    semesters = Semester.objects.filter(
        branch=branch
    )

    return render(
        request,
        'pyq/semester_list.html',
        {
            'branch': branch,
            'semesters': semesters
        }
    )


def subject_list(request, branch_name, semester_number):

    branch = get_object_or_404(
        Branch,
        name=branch_name
    )

    semester = get_object_or_404(
        Semester,
        branch=branch,
        number=semester_number
    )

    subjects = Subject.objects.filter(
        semester=semester
    )

    return render(
        request,
        'pyq/subject_list.html',
        {
            'branch': branch,
            'semester': semester,
            'subjects': subjects
        }
    )


def subject_detail(
    request,
    branch_name,
    semester_number,
    subject_id
):

    subject = get_object_or_404(
        Subject,
        id=subject_id
    )

    pyqs = PYQ.objects.filter(
        subject=subject
    )

    return render(
        request,
        'pyq/subject_detail.html',
        {
            'subject': subject,
            'pyqs': pyqs
        }
    )