from django.test import SimpleTestCase


class CompanySiteTests(SimpleTestCase):
    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Django Platforms Limited")

    def test_about_page_loads(self):
        response = self.client.get("/about/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About")

    def test_services_page_loads(self):
        response = self.client.get("/services/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Services")

    def test_contact_page_loads(self):
        response = self.client.get("/contact/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Contact")

    def test_projects_page_loads(self):
        response = self.client.get("/projects/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Projects built for real-world impact.")
