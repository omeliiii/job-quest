from django.test import TestCase
from .models import JobApplication
from django.core.exceptions import ValidationError
from django.utils import timezone

class JobApplicationTest(TestCase):
    
    def test_create_application_with_valid_data(self):
        now = timezone.now().date()

        app = JobApplication.objects.create(
            company = "devlogic",
            salary = (50000, 90000),
            platform = "linkedin",
            resume_type = "ATS",
            status = "applied",
            description = "Software Engineer position",
            url = "https://linkedin.com/jobs/123456789",
            date_applied = now
        )
        
        self.assertEqual(app.company, "devlogic")
        self.assertEqual(app.salary, (50000, 90000))
        self.assertEqual(app.platform, "linkedin")
        self.assertEqual(app.resume_type, "ATS")
        self.assertEqual(app.status, "applied")
        self.assertEqual(app.description, "Software Engineer position")
        self.assertEqual(app.url, "https://linkedin.com/jobs/123456789")
        self.assertEqual(app.date_applied, now)
        self.assertIsNone(app.date_scheduled)
        self.assertIsNone(app.date_not_considered)
        self.assertIsNone(app.date_rejected_introductory)
        self.assertIsNone(app.date_rejected_technical)
        self.assertIsNone(app.date_rejected_final)
        self.assertIsNone(app.date_offer)
        self.assertIsNone(app.date_accepted)

    def test_application_without_salary_and_date_applied_and_status(self):
        app = JobApplication.objects.create(
            company = "devlogic",
            platform = "linkedin",
            resume_type = "ATS",
            description = "Software Engineer position",
            url = "https://linkedin.com/jobs/123456789",
        )

        self.assertEqual(app.status, "applied")
        self.assertIsNone(app.salary)
        self.assertIsNotNone(app.date_applied)

    def test_invalid_platform(self):
        app = JobApplication.objects.create(
            company = "devlogic",
            platform = "tiktok",
            resume_type = "ATS",
            status = "applied",
            description = "Software Engineer position",
            url = "https://linkedin.com/jobs/123456789",
        )

        with self.assertRaises(ValidationError):
            app.full_clean()