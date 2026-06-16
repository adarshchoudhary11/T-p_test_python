# Q10. API Task: (5 Marks) 
# • Call this API: https://jsonplaceholder.typicode.com/users 
# • Check status code == 200 before processing 
# • Print Name, Email, Phone of ALL users 
# • Save all user data to 'users.json' 
# • Print total number of users fetched 
# • Handle all exceptions properly

import requests
import json
try:
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    if response.status_code == 200:
        users = response.json()
        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)
            print("Total number of users fetched:", len(users))
        for user in users:
            print("Name:", user["name"])
            print("Email:", user["email"])
            print("Phone:", user["phone"])
            print
        with open("users.json", "r") as file:
         users = json.load(file)
        print("Total number of users fetched:", len(users))
    
    else: 
     print("Error:", response.status_code)
except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to the API.")

except requests.exceptions.RequestException as e:

    print("Request Error:", e)
except ValueError as e:
    print("Error:", e)
except Exception as e:
    print("Error:", e)
    