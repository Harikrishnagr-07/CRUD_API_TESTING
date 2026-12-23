import requests

url = "http://127.0.0.1:5001/api/beneficiaries/1"

headers = {
    "Authorization": "Bearer demo-token-123",
    "Content-Type": "application/json"
}

data = {
    "name": "Krishna",
    "account_number": "9876543210"
}

response = requests.put(url, headers=headers, json=data)

print("PUT Method Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 200:
    result = response.json()

    print("Beneficiary ID:", result["id"])
    print("Updated Name:", result["name"])
    print("Updated Account Number:", result["account_number"])

    assert result["name"] == "Krishna"
    print("UPDATE BENEFICIARY API TEST PASSED")

else:
    print("UPDATE BENEFICIARY API TEST FAILED")
