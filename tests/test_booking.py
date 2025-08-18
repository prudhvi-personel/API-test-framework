import pytest
import requests
from config.config import BASE_URL

@pytest.fixture
def create_booking():
    booking_data = {
        "firstname": "John",
        "lastname": "Doe",
        "totalprice": 123,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2023-01-01",
            "checkout": "2023-01-10"
        },
        "additionalneeds": "Breakfast"
    }
    response = requests.post(f"{BASE_URL}/booking", json=booking_data)
    yield response.json()
    # Cleanup: delete the booking after the test
    if response.status_code == 200:
        booking_id = response.json()['bookingid']
        requests.delete(f"{BASE_URL}/booking/{booking_id}")

def test_create_booking(create_booking):
    assert create_booking['bookingid'] is not None
    assert create_booking['booking']['firstname'] == "John"
    assert create_booking['booking']['lastname'] == "Doe"

def test_get_booking(create_booking):
    booking_id = create_booking['bookingid']
    response = requests.get(f"{BASE_URL}/booking/{booking_id}")
    assert response.status_code == 200
    assert response.json()['firstname'] == "John"
    assert response.json()['lastname'] == "Doe"

def get_token():
    url = f"{BASE_URL}/auth"
    payload = {
        "username": "admin",
        "password": "password123"
    }
    response = requests.post(url, json=payload)
    assert response.status_code == 200
    return response.json()["token"]

def test_update_booking(create_booking):
    booking_id = create_booking['bookingid']
    updated_data = {
        "firstname": "Jane",
        "lastname": "Smith",
        "totalprice": 456,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2023-01-05",
            "checkout": "2023-01-15"
        },
        "additionalneeds": "Dinner"
    }
    token = get_token()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
       "Cookie": f"token={token}"
    }
    
    response = requests.put(f"{BASE_URL}/booking/{booking_id}", json=updated_data, headers=headers)
    assert response.status_code == 200
    updated_booking = response.json()
    assert updated_booking['firstname'] == "Jane"
    assert updated_booking['lastname'] == "Smith"

def test_delete_booking(create_booking):
    booking_id = create_booking['bookingid']
    token = get_token()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
       "Cookie": f"token={token}"
    }
    # Delete the booking

    response = requests.delete(f"{BASE_URL}/booking/{booking_id}", headers=headers)
    assert response.status_code == 201

    # Verify that the booking has been deleted
    response = requests.get(f"{BASE_URL}/booking/{booking_id}")
    assert response.status_code == 404

def test_create_booking_invalid_data():
    invalid_data = {
        "firstname": "",
        "lastname": "Doe"
    }
    response = requests.post(f"{BASE_URL}/booking", json=invalid_data)
    assert response.status_code == 500  # Expecting server error due to invalid data

def test_get_nonexistent_booking():
    response = requests.get(f"{BASE_URL}/booking/99999")  # Assuming this ID does not exist
    assert response.status_code == 404

def test_update_nonexistent_booking():
    updated_data = {
        "firstname": "Jane",
        "lastname": "Smith",
        "totalprice": 456,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2023-01-05",
            "checkout": "2023-01-15"
        },
        "additionalneeds": "Dinner"
    }
    token = get_token()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
       "Cookie": f"token={token}"
    }
    response = requests.put(f"{BASE_URL}/booking/999999", json=updated_data, headers=headers)  # Assuming this ID does not exist
    assert response.status_code in [404, 405]

def test_delete_nonexistent_booking():
    token = get_token()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
       "Cookie": f"token={token}"
    }
    response = requests.delete(f"{BASE_URL}/booking/999999", headers=headers)  # Assuming this ID does not exist
    assert response.status_code in [404, 405]