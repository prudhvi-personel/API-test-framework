# 📌 API Testing with Pytest & Requests

This project demonstrates **API Test Automation** using `pytest` and `requests` for the public API 👉 [Restful Booker](https://restful-booker.herokuapp.com/).  
The framework is designed to be **clean, modular, and scalable** for real-world API testing needs.

---

## 📂 Project Structure

```
api-testing-project/
│── config/
│   └── config.py        # Base URL and constants
│
│── tests/
│   ├── test_create_booking.py
│   ├── test_get_booking.py
│   ├── test_update_booking.py
│   ├── test_delete_booking.py
│   └── test_negative.py
│
│── utils/
│   └── api_client.py    # Reusable HTTP request functions
│
│── data/
│   └── test_data.json   # Test data for parameterized tests
│
│── pytest.ini           # Pytest configuration
│── requirements.txt     # Project dependencies
│── README.md            # Project documentation
```

---

## 🚀 Features

- ✅ Structured API automation framework  
- ✅ CRUD operation tests (Create, Read, Update, Delete)  
- ✅ Negative test scenarios  
- ✅ Modular helper functions for API calls  
- ✅ Test data-driven approach using JSON  
- ✅ Clear **assertions** for response validation  

---

## 🛠️ Setup & Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/api-testing-project.git
   cd api-testing-project
   ```

2. **Create Virtual Environment (Optional but Recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate    # Windows
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ Running the Tests

Run all tests with:
```bash
pytest -v
```

Run tests from a specific file:
```bash
pytest tests/test_create_booking.py -v
```

Run tests with detailed report:
```bash
pytest -vv --maxfail=3 --disable-warnings
```

---

## 📊 Example Test Case

Example: **Create Booking Test**
```python
def test_create_booking(api_client, test_data):
    response = api_client.post("/booking", test_data["valid_booking"])
    assert response.status_code == 200
    assert response.json()["booking"]["firstname"] == test_data["valid_booking"]["firstname"]
```

---

## 📂 Example Test Data (data/test_data.json)

```json
{
  "valid_booking": {
    "firstname": "John",
    "lastname": "Doe",
    "totalprice": 120,
    "depositpaid": true,
    "bookingdates": {
      "checkin": "2025-01-01",
      "checkout": "2025-01-10"
    },
    "additionalneeds": "Breakfast"
  },
  "invalid_booking": {
    "firstname": "",
    "lastname": "Doe"
  }
}
```

---

## 🧑‍💻 Author

👤 **Your Name**  
📧 your.email@example.com  
🌐 [GitHub Profile](https://github.com/your-username)

---

✨ Happy Testing! 🚀
