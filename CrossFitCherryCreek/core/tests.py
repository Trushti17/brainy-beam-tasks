from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from class_schedules.forms import FitnessClassForm
from class_schedules.models import FitnessClass
from attendance.models import Attendance
from fitness_programs.forms import FitnessProgramForm
from fitness_programs.models import FitnessProgram
from members.models import Member
from progress.models import ProgressEntry
from reservations.models import Reservation
from trainers.models import Trainer


User = get_user_model()


class PublicPageTests(TestCase):
    def test_home_and_catalog_pages_are_public(self):
        for url_name in ("home", "program_list", "trainer_list", "class_list"):
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)


class FormValidationTests(TestCase):
    def test_required_program_and_class_fields_are_validated(self):
        self.assertFalse(FitnessProgramForm({}).is_valid())
        self.assertFalse(FitnessClassForm({}).is_valid())

    def test_program_duration_and_fee_cannot_be_negative_or_zero(self):
        form = FitnessProgramForm(
            {
                "name": "Strength Training",
                "description": "Strength training",
                "duration_weeks": 0,
                "fee": "-1.00",
            }
        )

        self.assertFalse(form.is_valid())
        self.assertIn("duration_weeks", form.errors)
        self.assertIn("fee", form.errors)

    def test_class_duration_and_capacity_must_be_positive(self):
        trainer = Trainer.objects.create(name="Coach", specialization="Strength Training")
        form = FitnessClassForm(
            {
                "title": "Strength Training",
                "trainer": trainer.pk,
                "starts_at": "2030-01-01T10:00",
                "duration_minutes": 0,
                "capacity": 0,
                "description": "",
            }
        )

        self.assertFalse(form.is_valid())
        self.assertIn("duration_minutes", form.errors)
        self.assertIn("capacity", form.errors)

    def test_class_form_rejects_unknown_title(self):
        trainer = Trainer.objects.create(name="Coach", specialization="Strength")
        form = FitnessClassForm(
            {
                "title": "Unlisted Class",
                "trainer": trainer.pk,
                "starts_at": "2030-01-01T10:00",
                "duration_minutes": 60,
                "capacity": 15,
                "description": "",
            }
        )

        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_class_form_filters_trainers_by_class_category(self):
        expected_trainers = {
            "CrossFit Training": ["Priya Desai", "Rahul Sharma"],
            "Yoga & Fitness": ["Mittal Sharma"],
            "Strength Training": ["Karan Shah", "Sita Rathod"],
            "Weight Loss": ["Arjun Mehta", "Neha Joshi"],
        }

        for category, expected in expected_trainers.items():
            with self.subTest(category=category):
                form = FitnessClassForm({"title": category})
                actual = list(
                    form.fields["trainer"].queryset.values_list("name", flat=True)
                )
                self.assertEqual(actual, expected)

    def test_class_form_rejects_trainer_from_another_category(self):
        crossfit_trainer = Trainer.objects.get(name="Rahul Sharma")
        form = FitnessClassForm(
            {
                "title": "Yoga & Fitness",
                "trainer": crossfit_trainer.pk,
                "starts_at": "2030-01-01T10:00",
                "duration_minutes": 60,
                "capacity": 15,
                "description": "",
            }
        )

        self.assertFalse(form.is_valid())
        self.assertIn("trainer", form.errors)

    def test_invalid_program_submission_shows_errors_without_saving(self):
        staff = User.objects.create_user(
            username="staff",
            password="test-pass-123",
            is_staff=True,
        )
        self.client.force_login(staff)

        response = self.client.post(reverse("program_create"), {})

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertFalse(FitnessProgram.objects.exists())

    def test_invalid_registration_does_not_create_an_account(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "new-member",
                "password1": "short",
                "password2": "different",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="new-member").exists())
        self.assertContains(response, "Registration failed")

    def test_login_success_and_failure_show_status_messages(self):
        User.objects.create_user(
            username="valid-member",
            password="test-pass-123",
            is_staff=True,
        )

        failed_response = self.client.post(
            reverse("login"),
            {"username": "valid-member", "password": "wrong-password"},
        )
        self.assertEqual(failed_response.status_code, 200)
        self.assertContains(failed_response, "Login failed")
        self.assertContains(failed_response, 'role="dialog"')
        self.assertNotContains(
            failed_response,
            "Please enter a correct username and password.",
        )

        success_response = self.client.post(
            reverse("login"),
            {"username": "valid-member", "password": "test-pass-123"},
        )
        self.assertRedirects(
            success_response,
            reverse("class_list"),
            fetch_redirect_response=False,
        )
        followed_response = self.client.get(success_response.url)
        self.assertContains(followed_response, "Login successful")

    def test_member_login_and_registration_redirect_to_class_schedule(self):
        User.objects.create_user(username="existing-member", password="test-pass-123")

        login_response = self.client.post(
            reverse("login"),
            {"username": "existing-member", "password": "test-pass-123"},
        )
        self.assertRedirects(
            login_response,
            reverse("class_list"),
            fetch_redirect_response=False,
        )

        self.client.logout()
        register_response = self.client.post(
            reverse("register"),
            {
                "username": "registered-member",
                "password1": "Strong-pass-123",
                "password2": "Strong-pass-123",
            },
        )
        self.assertRedirects(
            register_response,
            reverse("class_list"),
            fetch_redirect_response=False,
        )


class StaffAccessTests(TestCase):
    def setUp(self):
        self.member = User.objects.create_user(username="member", password="test-pass-123")
        self.staff = User.objects.create_user(
            username="staff",
            password="test-pass-123",
            is_staff=True,
        )
        self.staff_urls = (
            "dashboard",
            "member_list",
            "member_add",
            "attendance_list",
            "attendance_create",
            "trainer_create",
            "program_create",
            "class_create",
        )

    def test_regular_member_cannot_open_staff_pages(self):
        self.client.force_login(self.member)

        for url_name in self.staff_urls:
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 403)

    def test_anonymous_user_is_redirected_from_staff_pages(self):
        response = self.client.get(reverse("member_list"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_staff_can_open_staff_pages(self):
        self.client.force_login(self.staff)

        for url_name in self.staff_urls:
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)

    def test_class_form_lists_title_choices_and_seeded_trainers(self):
        self.client.force_login(self.staff)

        response = self.client.get(reverse("class_create"))

        self.assertContains(response, '<select name="title"', html=False)
        self.assertContains(response, '<select name="trainer"', html=False)
        for title in (
            "CrossFit Training",
            "Yoga &amp; Fitness",
            "Strength Training",
            "Weight Loss",
        ):
            with self.subTest(title=title):
                self.assertContains(response, title)
        for name in (
            "Rahul Sharma",
            "Mittal Sharma",
            "Sita Rathod",
            "Arjun Mehta",
            "Priya Desai",
            "Karan Shah",
            "Neha Joshi",
        ):
            with self.subTest(trainer=name):
                self.assertContains(response, name)

    def test_program_form_uses_fitness_category_dropdown(self):
        self.client.force_login(self.staff)

        response = self.client.get(reverse("program_create"))

        self.assertContains(response, '<select name="name"', html=False)
        for category in (
            "CrossFit Training",
            "Yoga &amp; Fitness",
            "Strength Training",
            "Weight Loss",
        ):
            with self.subTest(category=category):
                self.assertContains(response, category)


class MemberRemovalTests(TestCase):
    def setUp(self):
        self.member_user = User.objects.create_user(
            username="remove-me",
            password="test-pass-123",
        )
        self.member = Member.objects.create(user=self.member_user)
        self.staff = User.objects.create_user(
            username="staff",
            password="test-pass-123",
            is_staff=True,
        )
        self.remove_url = reverse("member_remove", args=[self.member.pk])

    def test_removal_requires_staff_and_confirmation(self):
        response = self.client.get(self.remove_url)
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

        self.client.force_login(self.member_user)
        response = self.client.get(self.remove_url)
        self.assertEqual(response.status_code, 403)
        self.assertTrue(self.member_user.is_active)

        self.client.force_login(self.staff)
        response = self.client.get(self.remove_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "attendance, reservations, and progress records will be preserved")
        self.assertTrue(self.member_user.is_active)

    def test_staff_can_deactivate_member_without_deleting_history(self):
        ProgressEntry.objects.create(
            member=self.member_user,
            recorded_on="2027-01-01",
            notes="Keep this record",
        )
        Attendance.objects.create(member=self.member_user, date="2027-01-01")
        self.client.force_login(self.staff)

        response = self.client.post(self.remove_url)

        self.assertRedirects(
            response,
            reverse("member_list"),
            fetch_redirect_response=False,
        )
        self.member_user.refresh_from_db()
        self.assertFalse(self.member_user.is_active)
        self.assertTrue(Member.objects.filter(pk=self.member.pk).exists())
        self.assertTrue(ProgressEntry.objects.filter(member=self.member_user).exists())
        self.assertTrue(Attendance.objects.filter(member=self.member_user).exists())
        self.assertFalse(
            self.client.get(reverse("member_list")).context["members"].filter(
                pk=self.member.pk
            ).exists()
        )


class MemberCreationTests(TestCase):
    def setUp(self):
        self.staff = User.objects.create_user(
            username="member-creator",
            password="test-pass-123",
            is_staff=True,
        )
        self.client.force_login(self.staff)

    def test_staff_can_create_member_account_and_profile(self):
        response = self.client.post(
            reverse("member_add"),
            {
                "username": "new-member",
                "password1": "Member-Pass-123!",
                "password2": "Member-Pass-123!",
                "phone": "555-0101",
                "date_of_birth": "1990-01-02",
                "emergency_contact": "Emergency contact",
            },
        )

        self.assertRedirects(
            response,
            reverse("member_list"),
            fetch_redirect_response=False,
        )
        user = User.objects.get(username="new-member")
        self.assertTrue(user.check_password("Member-Pass-123!"))
        member = Member.objects.get(user=user)
        self.assertEqual(member.phone, "555-0101")
        self.assertEqual(member.date_of_birth.isoformat(), "1990-01-02")
        self.assertEqual(member.emergency_contact, "Emergency contact")
        members_page = self.client.get(reverse("member_list"))
        self.assertContains(members_page, "new-member")
        self.assertNotContains(members_page, "Add Member")

    def test_staff_profile_route_opens_add_form_and_members_keep_profile(self):
        members_page = self.client.get(reverse("member_list"))
        self.assertNotContains(members_page, "Add Member")

        profile_page = self.client.get(reverse("member_profile"))
        self.assertRedirects(
            profile_page,
            reverse("member_add"),
            fetch_redirect_response=False,
        )

        member_user = User.objects.create_user(username="regular-member")
        self.client.force_login(member_user)
        profile_page = self.client.get(reverse("member_profile"))
        self.assertEqual(profile_page.status_code, 200)
        self.assertContains(profile_page, "My Member Profile")
        self.assertNotContains(profile_page, "Add Member")

    def test_invalid_member_creation_does_not_create_account(self):
        response = self.client.post(
            reverse("member_add"),
            {
                "username": "invalid-member",
                "password1": "short",
                "password2": "different",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertFalse(User.objects.filter(username="invalid-member").exists())

    def test_similar_password_error_is_shown_in_popup(self):
        response = self.client.post(
            reverse("member_add"),
            {
                "username": "Ritu2026",
                "password1": "Ritu2026",
                "password2": "Ritu2026",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "too similar to the username")
        self.assertContains(response, 'role="dialog"')
        self.assertFalse(User.objects.filter(username="Ritu2026").exists())


class AttendanceWorkflowTests(TestCase):
    def setUp(self):
        self.member = User.objects.create_user(username="attendance-member")
        self.staff = User.objects.create_user(
            username="attendance-staff",
            is_staff=True,
        )
        self.client.force_login(self.staff)

    def test_staff_can_record_and_view_attendance(self):
        response = self.client.post(
            reverse("attendance_create"),
            {
                "member": self.member.pk,
                "date": "2027-01-01",
                "present": "on",
                "note": "Attended morning class",
            },
        )

        self.assertRedirects(
            response,
            reverse("attendance_list"),
            fetch_redirect_response=False,
        )
        attendance = Attendance.objects.get(member=self.member)
        self.assertTrue(attendance.present)
        self.assertEqual(attendance.note, "Attended morning class")

        list_response = self.client.get(reverse("attendance_list"))
        self.assertContains(list_response, "attendance-member")
        self.assertContains(list_response, "Present")
        self.assertContains(list_response, "Attendance saved")

    def test_duplicate_member_date_attendance_is_rejected(self):
        Attendance.objects.create(member=self.member, date="2027-01-01")

        response = self.client.post(
            reverse("attendance_create"),
            {
                "member": self.member.pk,
                "date": "2027-01-01",
                "present": "on",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertEqual(Attendance.objects.filter(member=self.member).count(), 1)


class MemberWorkflowTests(TestCase):
    def setUp(self):
        self.member = User.objects.create_user(username="member", password="test-pass-123")
        self.other_member = User.objects.create_user(username="other", password="test-pass-123")

    def test_member_profile_is_created_and_updated_for_current_user(self):
        self.client.force_login(self.member)
        response = self.client.post(
            reverse("member_profile"),
            {
                "phone": "555-0101",
                "date_of_birth": "1990-01-02",
                "emergency_contact": "Contact",
            },
        )

        self.assertRedirects(
            response,
            reverse("member_profile"),
            fetch_redirect_response=False,
        )
        member = Member.objects.get(user=self.member)
        self.assertEqual(member.phone, "555-0101")
        profile_response = self.client.get(reverse("member_profile"))
        self.assertContains(profile_response, "Your member record was saved successfully")
        self.assertContains(profile_response, "555-0101")
        self.assertContains(profile_response, "Contact")
        self.assertFalse(Member.objects.filter(user=self.other_member).exists())

    def test_member_can_only_see_own_progress(self):
        own_entry = ProgressEntry.objects.create(
            member=self.member,
            recorded_on="2026-01-01",
            notes="My progress",
        )
        ProgressEntry.objects.create(
            member=self.other_member,
            recorded_on="2026-01-01",
            notes="Private progress",
        )
        self.client.force_login(self.member)

        response = self.client.get(reverse("progress_list"))

        self.assertEqual(list(response.context["entries"]), [own_entry])

    def test_member_can_book_class_and_get_requests_do_not_book(self):
        trainer = Trainer.objects.create(name="Coach", specialization="Strength")
        fitness_class = FitnessClass.objects.create(
            title="Strength",
            trainer=trainer,
            starts_at=timezone.now() + timedelta(days=1),
            capacity=1,
        )
        self.client.force_login(self.member)

        response = self.client.get(reverse("reserve_class", args=[fitness_class.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Reservation.objects.exists())

        response = self.client.post(reverse("reserve_class", args=[fitness_class.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            Reservation.objects.filter(member=self.member, fitness_class=fitness_class).count(),
            1,
        )
        schedule_response = self.client.get(reverse("class_list"))
        self.assertContains(schedule_response, "Booking saved successfully")
        self.assertContains(schedule_response, "Strength")
        self.assertContains(schedule_response, "Coach")

        self.client.post(reverse("reserve_class", args=[fitness_class.pk]))
        self.assertEqual(Reservation.objects.filter(fitness_class=fitness_class).count(), 1)


class ApiAccessTests(TestCase):
    def setUp(self):
        self.member = User.objects.create_user(username="member", password="test-pass-123")
        self.staff = User.objects.create_user(
            username="staff",
            password="test-pass-123",
            is_staff=True,
        )
        self.api = APIClient()

    def test_catalog_api_is_public_and_member_writes_are_forbidden(self):
        response = self.api.get("/api/programs/")
        self.assertEqual(response.status_code, 200)

        self.api.force_authenticate(user=self.member)
        response = self.api.post(
            "/api/programs/",
            {"name": "Strength Training", "description": "Strength training"},
            format="json",
        )
        self.assertEqual(response.status_code, 403)

    def test_staff_can_create_program_through_api(self):
        self.api.force_authenticate(user=self.staff)
        response = self.api.post(
            "/api/programs/",
            {"name": "Strength Training", "description": "Strength training"},
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["name"], "Strength Training")
