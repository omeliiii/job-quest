from django.db import models
from django.contrib.postgres.fields import IntegerRangeField

class JobApplication(models.Model):
    PLATFORM_CHOICES = [
        ("linkedin", "Linkedin"),
        ("workatstartup", "YCombinator"),
        ("greenhouse", "Greenhouse"),
        ("wellfound", "Wellfound"),
        ("f6s", "F6s"),
        ("ashby", "Ashby"),
        ("datapizza", "Datapizza"),
    ]

    RESUME_CHOICES = [
        ("ats", "ATS"),
        ("europass", "Europass"),
    ]

    STATUS_CHOICES = [
        ("applied", "Applied"),
        ("scheduled", "Scheduled"),
        ("not_considered", "Not Considered"),
        ("rejected_introductory", "Rejected Introductory"),
        ("rejected_technical", "Rejected Technical"),
        ("rejected_final", "Rejected Final"),
        ("offer", "Offer"),
        ("accepted", "Accepted"),
    ]
    
    company = models.CharField(max_length=100)
    salary = IntegerRangeField(null=True, blank=True)
    platform = models.CharField(max_length=100, choices=PLATFORM_CHOICES)
    resume_type = models.CharField(max_length=100, choices=RESUME_CHOICES)
    status = models.CharField(max_length=100, choices=STATUS_CHOICES, default="applied")
    description = models.TextField(null=True, blank=True)
    url = models.URLField(max_length=500)
    date_applied = models.DateField(auto_now_add=True)
    date_scheduled = models.DateField(null=True)
    date_not_considered = models.DateField(null=True)
    date_rejected_introductory = models.DateField(null=True)
    date_rejected_technical = models.DateField(null=True)
    date_rejected_final = models.DateField(null=True)
    date_offer = models.DateField(null=True)
    date_accepted = models.DateField(null=True)

    def __str__(self):
        return f"{self.company} - {self.resume_type} - {self.date_applied}"