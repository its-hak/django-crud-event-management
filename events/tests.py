import pytest
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

from .models import Event

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user(db):
    return User.objects.create_user(
        username='user1',
        email='user1@example.com',
        password='password123',
    )


@pytest.fixture
def other_user(db):
    return User.objects.create_user(
        username='user2',
        email='user2@example.com',
        password='password123',
    )


@pytest.fixture
def event(db, user):
    return Event.objects.create(
        title='Test Event',
        description='Test desc',
        date=timezone.now(),
        location='Test Location',
        owner=user,
    )


def test_get_events_public(api_client, event):
    url = reverse('event-list')
    response = api_client.get(url)
    assert response.status_code == 200
    assert len(response.data) == 1


def test_create_event_requires_auth(api_client):
    url = reverse('event-list')
    response = api_client.post(url, data={'title': 'No Auth'})
    assert response.status_code == 401


def test_owner_can_update_event(api_client, user, event):
    api_client.force_authenticate(user=user)
    url = reverse('event-detail', args=[event.id])
    response = api_client.patch(url, data={'title': 'Updated'})
    assert response.status_code == 200
    event.refresh_from_db()
    assert event.title == 'Updated'


def test_non_owner_cannot_update_event(api_client, other_user, event):
    api_client.force_authenticate(user=other_user)
    url = reverse('event-detail', args=[event.id])
    response = api_client.patch(url, data={'title': 'Hack'})
    assert response.status_code == 403


def test_attend_event(api_client, user, event):
    api_client.force_authenticate(user=user)
    url = reverse('event-attend', args=[event.id])
    response = api_client.post(url)
    assert response.status_code == 200
    assert event.attendees.filter(id=user.id).exists()
