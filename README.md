# 🏠 PG Finder API using Gemini + FastAPI

This project provides a simple API built with **FastAPI** that uses **Google Gemini 2.5 Flash** and **Google Maps / Search tools** to find nearby Paying Guest (PG) accommodations, hostels, or co-living spaces based on specific location.

---

## 🚀 Features

- Fetches **nearby PGs** using Gemini’s real-world search and maps capabilities  
- Returns clean **structured JSON** output  
- Includes details like:
  - 🏘️ Name
  - 📍 Address
  - ⭐ Rating
  - 💬 Review Count
  - ☎️ Phone Number
- Configurable search radius and number of PGs to return  
- Built using **FastAPI** for high performance and easy integration

---

## 🧠 Tech Stack

| Component | Description |
|------------|-------------|
| **FastAPI** | Web framework for building APIs |
| **Google Gemini API** | Used for content generation and data retrieval |
| **Google Maps / Search Tools** | Used to fetch accurate PG information |
| **Python-dotenv** | Loads environment variables securely from `.env` |

---

## 📦 Setup & Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/pg-finder-gemini-api.git
cd pg-finder-gemini-api
```

### 2️⃣ Create a virtual environment
```bash
python -m venv venv
```

### 3️⃣ Activate the environment
- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 4️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 5️⃣ Set up environment variables

Create a file named **`.env`** in the project root and add:
```bash
gemini_api_key=your_google_gemini_api_key_here
```

---

## 🧩 API Endpoints

### **POST** `/get_nearby_pgs`

**Description:**  
Fetches nearby Paying Guest accommodations within the given radius.

**Request Body (JSON):**
```json
{
  "latitude": 12.9716,
  "longitude": 77.5946,
  "radius_km": 2,
  "num_pgs": 5
}
```

**Response Example:**
```json
{
  "accommodations": [
    {
      "name": "CENTRAL PG FOR MEN",
      "address": "20, Circular St, Shanti Nagar, Bengaluru, Karnataka 560027, India",
      "rating": 4.9,
      "reviewCount": 164,
      "phoneNumber": "+91 95380 75811"
    },
    {
      "name": "Urbn Stay Women's PG",
      "address": "328/A, 2nd Cross Lakshmi Rd, Bengaluru, Karnataka 560027, India",
      "rating": 4.6,
      "reviewCount": 81,
      "phoneNumber": "+91 63620 05763"
    }
  ]
}
```

---

## ▶️ Run the API

```bash
uvicorn api:app --reload
```

The app will start at:  
👉 **http://127.0.0.1:8000**

Open `http://127.0.0.1:8000/docs` for Swagger UI to test endpoints easily.
