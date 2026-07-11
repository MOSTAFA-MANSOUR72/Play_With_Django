from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import DonationForm, ProjectForm
from .models import Category, Donation, Project, Tag


def home(request):
    featured = Project.objects.filter(is_active=True).select_related('owner', 'category').order_by('-created_at')[:6]
    total_projects = Project.objects.filter(is_active=True).count()
    total_donations = Donation.objects.aggregate(s=Sum('amount'))['s'] or 0
    total_backers = Donation.objects.values('donor').distinct().count()
    return render(request, 'projects/home.html', {
        'featured_projects': featured,
        'total_projects': total_projects,
        'total_donations': total_donations,
        'total_backers': total_backers,
    })


def project_list(request):
    projects = Project.objects.filter(is_active=True).select_related('owner', 'category')

    category_slug = request.GET.get('category')
    tag_slug = request.GET.get('tag')
    date_filter = request.GET.get('date')
    sort = request.GET.get('sort', '-created_at')

    if category_slug:
        projects = projects.filter(category__slug=category_slug)

    if tag_slug:
        projects = projects.filter(tags__slug=tag_slug)

    if date_filter:
        projects = projects.filter(start_date__lte=date_filter, end_date__gte=date_filter)

    sort_options = {
        'newest': '-created_at',
        'target_asc': 'target',
        'target_desc': '-target',
        'deadline': 'end_date',
    }
    order = sort_options.get(sort, '-created_at')
    projects = projects.order_by(order).distinct()

    paginator = Paginator(projects, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()
    tags = Tag.objects.all()

    context = {
        'page_obj': page_obj,
        'categories': categories,
        'tags': tags,
        'current_sort': sort,
        'current_category': category_slug,
        'current_tag': tag_slug,
        'current_date': date_filter,
    }
    return render(request, 'projects/project_list.html', context)


def project_detail(request, pk):
    project = get_object_or_404(
        Project.objects.select_related('owner', 'category').prefetch_related('tags'),
        pk=pk,
    )
    total_raised = project.total_raised()
    backer_count = project.backer_count()
    progress = int(total_raised / project.target * 100) if project.target > 0 else 0
    recent_donors = Donation.objects.filter(project=project, anonymous=False).select_related('donor').order_by('-created_at')[:10]
    donation_form = DonationForm()
    return render(request, 'projects/project_detail.html', {
        'project': project,
        'total_raised': total_raised,
        'backer_count': backer_count,
        'progress': progress,
        'recent_donors': recent_donors,
        'donation_form': donation_form,
    })


@login_required
def donate(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.owner == request.user:
        messages.error(request, 'You cannot donate to your own project.')
        return redirect('project_detail', pk=pk)
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            donation = form.save(commit=False)
            donation.project = project
            donation.donor = request.user
            donation.save()
            messages.success(request, f'Thank you! Your donation of EGP {donation.amount} has been received.')
        else:
            messages.error(request, 'Invalid donation amount.')
    return redirect('project_detail', pk=pk)


@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            _save_tags(project, form.cleaned_data['tags_input'])
            messages.success(request, 'Project created!')
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm()
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Start a New Campaign'})


@login_required
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.owner != request.user:
        messages.error(request, 'You can only edit your own projects.')
        return redirect('project_detail', pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            _save_tags(project, form.cleaned_data['tags_input'])
            messages.success(request, 'Project updated!')
            return redirect('project_detail', pk=project.pk)
    else:
        form = ProjectForm(instance=project)
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Edit Campaign'})


@login_required
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if project.owner != request.user:
        messages.error(request, 'You can only delete your own projects.')
        return redirect('project_detail', pk=pk)
    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Project deleted.')
        return redirect('project_list')
    return render(request, 'projects/project_confirm_delete.html', {'project': project})


def _save_tags(project, tags_input):
    project.tags.clear()
    if tags_input:
        for name in [t.strip() for t in tags_input.split(',') if t.strip()]:
            tag, _ = Tag.objects.get_or_create(
                name=name,
                defaults={'slug': name.lower().replace(' ', '-')},
            )
            project.tags.add(tag)
