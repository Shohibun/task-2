import requests

url = "https://httpbin.org/post"  
payload = [
    {
        "id": 1,
        "name": "Alice",
        "category": "A",
        "sub_category": "X",
    },
    {
        "id": 2,
        "name": "Bob",
        "category": "B",
        "sub_category": "Y",
    },{
        "id": 3,
        "name": "Charlie",
        "category": "A",
        "sub_category": "Z",
    },{
        "id": 4,
        "name": "David",
        "category": "B",
        "sub_category": "X",
    },
]

try:
    response = requests.post(url, json=payload)
    response.raise_for_status()  

    print(f"Status Code: {response.status_code}")
    print(f"Response JSON: {response.json()}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")



# =================OUTPUT=================
{
    "A": {
        "X": [
            {
                "id": 1, "name": "Alice", 
            }
        ],
        "Z": [
            {
                "id": 3, "name": "Charlie", 
            }
        ]
    },
    "B": {
        "Y": [
            {
                "id": 2, "name": "Bob", 
            }
        ],
        "X": [
            {
                "id": 4, "name": "David", 
            }
        ]
    }
}

