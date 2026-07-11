from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from accounts.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=200)
    details = models.TextField()
    target = models.DecimalField(max_digits=12, decimal_places=2)
    start_date = models.DateField()
    end_date = models.DateField()
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, related_name='projects'
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name='projects')
    cover_image = models.ImageField(upload_to='covers/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def clean(self):
        if self.target is not None and self.target <= 0:
            raise ValidationError({'target': 'Target amount must be greater than 0.'})
        if self.start_date and self.end_date and self.end_date <= self.start_date:
            raise ValidationError({'end_date': 'End date must be after start date.'})
        if self.start_date and self.start_date < timezone.now().date():
            raise ValidationError({'start_date': 'Start date cannot be in the past.'})

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    def total_raised(self):
        return Donation.objects.filter(project=self).aggregate(
            total=models.Sum('amount')
        )['total'] or 0

    def backer_count(self):
        return Donation.objects.filter(project=self).count()

    def __str__(self):
        return self.title


class Donation(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='donations')
    donor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='donations')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    anonymous = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        donor_name = self.donor.get_full_name() if self.donor and not self.anonymous else 'Anonymous'
        return f'{donor_name} - EGP {self.amount} - {self.project.title}'
