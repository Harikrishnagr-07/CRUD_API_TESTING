
# Banking REST API - Python Flask

## Project Overview

This project implements a simple Banking REST API using Python Flask.

It provides REST API endpoints to perform banking operations such as:

- Customer Login
- Check Account Balance
- Add Beneficiary
- View Beneficiaries
- Update Beneficiary
- Delete Beneficiary
- Transfer Money
- View Transaction History

The APIs are tested using Python Requests library.

## Technologies Used

- Python
- Flask
- REST API
- Requests Library
- JSON
- HTTP Methods (GET, POST, PUT, DELETE)
- VS Code

## Project Structure

banking_api/
│
├── app.py
├── test_get.py
├── test_post.py
├── test_put.py
├── test_delete.py
├── requirements.txt
└── README.md

## Installation

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to Project Folder

```bash
cd banking_api
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```bash
venv\Scripts\Activate.ps1
```

### Step 5: Install Required Packages

```bash
pip install -r requirements.txt
```

## Running the Flask Application

Start the Flask server using:

```bash
python app.py
```

The application runs at:

http://127.0.0.1:5001

## Authentication

The API uses Bearer Token Authentication.

Demo Credentials:

Username: rahul

Password: rahul123

Token: demo-token-123

Authorization Header:

```python
headers = {
    "Authorization": "Bearer demo-token-123",
    "Content-Type": "application/json"
}
```

## API Endpoints

### 1. Login API

- Method: POST
- URL: /api/login
- Purpose: Authenticate the customer.

### 2. Account Balance API

- Method: GET
- URL: /api/accounts/101/balance
- Purpose: Retrieve customer account balance.

### 3. Add Beneficiary API

- Method: POST
- URL: /api/beneficiaries
- Purpose: Add a new beneficiary.

### 4. View Beneficiaries API

- Method: GET
- URL: /api/beneficiaries
- Purpose: Retrieve all beneficiaries.

### 5. Update Beneficiary API

- Method: PUT
- URL: /api/beneficiaries/1
- Purpose: Update beneficiary details.

### 6. Money Transfer API

- Method: POST
- URL: /api/transfers
- Purpose: Transfer money to a registered beneficiary.

### 7. Transaction History API

- Method: GET
- URL: /api/transactions
- Purpose: View transaction history.

### 8. Delete Beneficiary API

- Method: DELETE
- URL: /api/beneficiaries/1
- Purpose: Delete a beneficiary using beneficiary ID.

## HTTP Status Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Request successful |
| 201 | Resource created successfully |
| 400 | Bad request |
| 401 | Unauthorized |
| 404 | Resource not found |

## API Testing

The APIs are tested using the Python Requests library.

### GET Testing

```bash
python test_get.py
```

### POST Testing

```bash
python test_post.py
```

### PUT Testing

```bash
python test_put.py
```

### DELETE Testing

```bash
python test_delete.py
```

## Testing Workflow

1. Start the Flask application.
2. Execute the GET request to check account balance.
3. Execute the POST request to add a beneficiary.
4. Execute the PUT request to update beneficiary details.
5. Execute the DELETE request to remove the beneficiary.
6. Verify the API response status codes and response data.

## Expected Results

- API requests should return appropriate HTTP status codes.
- Authentication should be validated using the Bearer Token.
- Beneficiary details should be added, retrieved, updated and deleted successfully.
- Invalid requests should return appropriate error messages.
- Money transfers should update the account balance.
- Transaction history should display successful transfers.

## Author

Python REST API Practice Project

## Note

This is a demonstration banking application.
It uses in-memory storage and hardcoded authentication credentials.

It is intended for learning and API testing purposes only,
not for real banking transactions.
