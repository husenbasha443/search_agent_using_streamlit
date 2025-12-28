

```markdown
# 📦 Search Agents Application (Streamlit)

This project is a **Streamlit-based Search Agents application** built in **Python** that allows users to search for:

* 🎬 Movies (using OMDb API)
* 📚 Books (using Google Books API – title or ISBN)

The application provides a **simple web UI** where users can search movies or books,
view details, and store results locally using JSON files.

---

## 🚀 Features

* 🎬 Movie Search by title
* 📚 Book Search by title or ISBN
* 🧠 Automatic detection of ISBN vs title
* 💾 Local JSON storage (caching results)
* 🌐 External API integration
* 🖥️ Clean Streamlit UI with tabs

---

## 📁 Project Structure

```

search_agents_streamlit/
│
├── .venv/                     
│
├── data/                      
│   ├── books.json
│   └── movies.json
│
├── book_search.py             
├── movie_search.py           
├── app.py                     
├── requirements.txt
├── .env                      
└── README.md

```

---

## ⚙️ Requirements

* Python **3.10+**
* Internet connection
* Streamlit
* OMDb API key (for movie search)

---

## 🔑 API Keys

### 🎬 OMDb API (Required)

Create a free OMDb API key:
👉 https://www.omdbapi.com/apikey.aspx

Create a `.env` file in the project root:

```

OMDB_API_KEY=your_real_api_key_here

````

⚠️ Do NOT add quotes.

Google Books API does **not** require an API key.

---

## 📦 Installation

### 1️⃣ Create & activate virtual environment

```bash
python -m venv .venv
````

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

`requirements.txt`

```
streamlit
requests
python-dotenv
```

---

## 🗂 Initialize Data Files (IMPORTANT)

Create these files if they do not exist:

```
data/books.json
data/movies.json
```

Add the following content to both files:

```json
[]
```

This prevents JSON parsing errors.

---

## ▶️ Run the Application

From the project root directory:

```bash
streamlit run app.py
```

---

## 🌐 Open in Browser

After running the command, Streamlit will display a URL like:

```
http://localhost:8501
```

Open it in your browser.

---

## 👤 Author

**Husen Basha**
