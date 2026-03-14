# 🔗 URL Shortener (Python + Flask)

A simple and modern **URL Shortener Web Application** built with **Python, Flask, and SQLite**.
This application converts long URLs into short, shareable links and redirects users to the original URL when the shortened link is accessed.

---

# 📌 Features

* Convert long URLs into short links
* Automatic unique short code generation
* Redirect shortened links to the original URL
* Track number of clicks on each link
* View recent shortened URLs
* Clean and smooth modern UI
* SQLite database storage
* Copy shortened URL with one click

---

# 🛠 Technologies Used

* **Python 3**
* **Flask**
* **SQLite**
* **HTML5**
* **CSS3**
* **JavaScript**

---

# 📂 Project Structure

```
url_shortener
│
├── app.py
├── requirements.txt
├── urls.db
│
├── templates
│   ├── base.html
│   ├── index.html
│   └── error.html
│
└── static
    ├── css
    │   └── style.css
    └── js
        └── script.js
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/url-shortener.git
cd url-shortener
```

---

## 2️⃣ Create Virtual Environment

Windows:

```
python -m venv .venv
```

Activate environment:

```
.venv\Scripts\activate
```

---

## 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```
python app.py
```

The application will start at:

```
http://127.0.0.1:5000
```

Open this link in your browser.

---

# 🗄 Database

The project uses **SQLite**.

The database file:

```
urls.db
```

Table Structure:

| Column       | Description           |
| ------------ | --------------------- |
| id           | Unique ID             |
| original_url | The original long URL |
| short_code   | Generated short code  |
| created_at   | Timestamp             |
| click_count  | Number of visits      |

---

# 🔄 How It Works

1. User enters a long URL.
2. The application validates the URL.
3. A unique short code is generated.
4. The original URL and short code are stored in the database.
5. A shortened URL is returned to the user.
6. When the short URL is accessed, the app redirects to the original URL.

---

# 📸 Example

Input URL:

```
https://www.google.com
```

Generated Short URL:

```
http://127.0.0.1:5000/aB12Xy
```

---

# 🚀 Future Improvements

* Custom short URLs
* QR code generation
* User authentication
* Link expiration
* Analytics dashboard
* Admin panel

---

# 👨‍💻 Author

**Arpit**

Python Flask Project

---

# 📄 License

This project is for **educational purposes**.
