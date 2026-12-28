# 🌐 REST API Data Fetching Using Python

## 📌 Project Overview

This project demonstrates how to fetch data from a REST API using Python's `requests` library.

The application connects to the JSONPlaceholder API, retrieves post data in JSON format, and displays the first five posts, including their Post ID, User ID, Title, and Body.

## 🚀 Features

- Connects to a REST API using Python.
- Retrieves data from the JSONPlaceholder API.
- Converts JSON response into Python data.
- Displays the total number of posts.
- Displays details of the first five posts.
- Checks HTTP response status.
- Handles API request errors.

## 🛠️ Technologies Used

- **Python** – Programming language.
- **Requests Library** – To send HTTP GET requests.
- **JSON** – To process API response data.
- **JSONPlaceholder** – Free fake REST API for testing.

## 📂 Project Structure

```text
REST-API-Project/
│
├── rest_api.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repository-name.git
```

### 2. Navigate to the Project Folder

```bash
cd your-repository-name
```

### 3. Install Required Library

```bash
pip install requests
```

### 4. Run the Application

```bash
python rest_api.py
```

## 💻 Sample Output

```text
===== REST API DATA =====
Total Posts: 100

-------------------------
Post ID : 1
User ID : 1
Title   : sunt aut facere repellat provident occaecati
Body    : quia et suscipit suscipit recusandae consequuntur
          expedita et cum reprehenderit molestiae ut ut
```

*Note: The actual output contains 100 posts in total, but the program displays only the first five.*

## 🌐 API Used

**JSONPlaceholder REST API**

API Endpoint:
https://jsonplaceholder.typicode.com/posts

This API provides sample post data for testing and learning REST API concepts.

## 🔍 How It Works

1. Import the `requests` library.
2. Define the REST API URL.
3. Send an HTTP GET request.
4. Check whether the response status code is 200.
5. Convert the response into JSON format.
6. Count the total number of posts.
7. Display the first five posts.
8. Display an error message if the request fails.

## 🎯 Learning Outcomes

- Understanding REST API concepts.
- Learning HTTP GET requests.
- Fetching data from online APIs.
- Working with JSON responses.
- Understanding HTTP status codes.
- Processing API data using Python loops and conditions.

## 👩‍💻 Author

**Bhavya Shri**

## 📄 License

This project is developed for educational and learning purposes.
