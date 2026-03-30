from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Question, Choice, Submission, Enrollment

def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    enrollment = Enrollment.objects.filter(course=course).first()

    if request.method == 'POST':
        submission = Submission.objects.create(
            enrollment=enrollment
        )

        choices = request.POST.getlist('choice')
        selected_choices = Choice.objects.filter(id__in=choices)
        submission.choices.set(selected_choices)

        return redirect('show_exam_result',
                        course_id=course.id,
                        submission_id=submission.id)

    return render(request, 'exam.html', {'course': course})


def show_exam_result(request, course_id, submission_id):
    submission = get_object_or_404(Submission, pk=submission_id)

    selected_choices = submission.choices.all()

    total_score = 0
    possible_score = 0

    for choice in selected_choices:
        if choice.is_correct:
            total_score += 1
        possible_score += 1

    context = {
        'course': submission.enrollment.course,
        'submission': submission,
        'score': total_score,
        'total': possible_score
    }

    return render(request, 'result.html', context)