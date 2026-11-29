from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import ContactMessage, Service


class AdminAndPublicApiTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.admin = User.objects.create_superuser(
            username='testadmin',
            email='testadmin@innovationark.local',
            password='testpassword123',
        )

    def test_public_services_seeded_and_write_protected(self):
        res = self.client.get('/api/services/')
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        slugs = [item['slug'] for item in res.data]
        self.assertIn('web-development', slugs)
        self.assertIn('ai-automation', slugs)

        # Anonymous user cannot create service
        unauth = self.client.post('/api/services/', {'slug': 'new-svc', 'title': 'New'}, format='json')
        self.assertIn(unauth.status_code, (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN))

    def test_admin_service_crud(self):
        self.client.force_authenticate(user=self.admin)
        create_res = self.client.post(
            '/api/services/',
            {
                'slug': 'custom-qa',
                'title': 'QA & Testing',
                'short_title': 'QA',
                'client_need': 'We need automated tests.',
                'one_liner': 'End-to-end QA pipelines.',
                'what_we_build': ['Playwright suites'],
                'deliverables': ['Test reports'],
                'sort_order': 5,
            },
            format='json',
        )
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        svc_id = create_res.data['id']

        patch_res = self.client.patch(
            f'/api/services/{svc_id}/',
            {'is_published': False, 'title': 'QA & Test Automation'},
            format='json',
        )
        self.assertEqual(patch_res.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_res.data['title'], 'QA & Test Automation')
        self.assertFalse(patch_res.data['is_published'])

        del_res = self.client.delete(f'/api/services/{svc_id}/')
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Service.objects.filter(id=svc_id).exists())

    def test_structured_contact_submission_with_target_date(self):
        res = self.client.post(
            '/api/contacts/',
            {
                'name': 'Tanvir',
                'email': 'tanvir@example.com',
                'message': 'Need an inventory and order portal.',
                'service_needed': 'Web platform',
                'budget_range': '$1,500 – $5,000',
                'timeline': 'Have a target date',
                'target_date': '2026-02-15',
                'deadline_context': 'Preferred launch before event',
            },
            format='json',
        )
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        msg = ContactMessage.objects.get(id=res.data['id'])
        self.assertEqual(msg.service_needed, 'Web platform')
        self.assertEqual(msg.target_date, '2026-02-15')
        self.assertEqual(msg.deadline_context, 'Preferred launch before event')

        # Admin can read and mark as read
        self.client.force_authenticate(user=self.admin)
        list_res = self.client.get('/api/contacts/')
        self.assertEqual(list_res.status_code, status.HTTP_200_OK)
        self.assertEqual(list_res.data[0]['target_date'], '2026-02-15')

        patch_res = self.client.patch(f'/api/contacts/{msg.id}/', {'is_read': True}, format='json')
        self.assertEqual(patch_res.status_code, status.HTTP_200_OK)
        self.assertTrue(patch_res.data['is_read'])

    def test_booking_and_content_block_endpoints(self):
        book_res = self.client.post(
            '/api/bookings/',
            {
                'name': 'Nila',
                'email': 'nila@example.com',
                'project_type': 'AI and automation',
                'preferred_date': '2026-12-01',
                'preferred_time': '02:00 PM',
                'timezone': 'Asia/Dhaka',
                'brief': 'Invoice extraction demo',
            },
            format='json',
        )
        self.assertEqual(book_res.status_code, status.HTTP_201_CREATED)
        booking_id = book_res.data['id']

        self.client.force_authenticate(user=self.admin)
        update_res = self.client.patch(
            f'/api/bookings/{booking_id}/',
            {'status': 'confirmed', 'internal_note': 'Sent Meet link'},
            format='json',
        )
        self.assertEqual(update_res.status_code, status.HTTP_200_OK)
        self.assertEqual(update_res.data['status'], 'confirmed')

        block_res = self.client.post(
            '/api/content/',
            {
                'key': 'hero',
                'label': 'Hero Section',
                'value': {'title': 'Digital products.'},
                'is_published': True,
            },
            format='json',
        )
        self.assertEqual(block_res.status_code, status.HTTP_201_CREATED)

        public_blocks = self.client.get('/api/content/')
        self.assertEqual(public_blocks.status_code, status.HTTP_200_OK)
        self.assertEqual(public_blocks.data[0]['key'], 'hero')
