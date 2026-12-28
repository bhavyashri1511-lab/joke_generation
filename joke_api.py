
import requests
url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    print("===== REST API DATA =====")
    print("Total Posts:", len(data))
    for post in data[:5]:
        print("\n-------------------------")
        print("Post ID :", post["id"])
        print("User ID :", post["userId"])
        print("Title   :", post["title"])
        print("Body    :", post["body"])
else:
    print("Error fetching data!")
    print("Status Code:", response.status_code)
