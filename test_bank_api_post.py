import requests

url = "http://127.0.0.1:5001/api/beneficiaries"

headers = {
    "Authorization": "Bearer demo-token-123",
    "Content-Type": "application/json"
}

data = {
    "name": "Hari",
    "account_number": "1234567890"
}

response = requests.post(url, headers=headers, json=data)

print("POST Method Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 201:
    result = response.json()

    print("Beneficiary ID:", result["id"])
    print("Beneficiary Name:", result["name"])
    print("Account Number:", result["account_number"])

    assert result["name"] == "Hari"
    print("ADD BENEFICIARY API TEST PASSED")

else:
    print("ADD BENEFICIARY API TEST FAILED")
