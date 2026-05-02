# PDFusion

A local, privacy-first PDF merging tool built with Flask. All processing happens on your machine — no files are sent to any external server.

---

## Prerequisites

- Python 3.9 or later
- pip3

---

## Installation

1. **Clone or download the project**

   ```bash
   git clone <repo-url>
   cd PDFusion
   ```

2. **Install dependencies**

   ```bash
   pip3 install -r requirements.txt
   ```

   This installs:
   | Package | Purpose |
   |---------|---------|
   | `flask` | Web framework |
   | `pypdf2` | PDF reading and writing |
   | `werkzeug` | WSGI utilities (Flask dependency) |

---

## Running the app

```bash
python3 app.py
```

The server starts at **http://127.0.0.1:5000** in debug mode.

---

## Usage

1. Open **http://127.0.0.1:5000** in your browser.
2. Go to **Merge PDFs** (navbar or the _Get Started_ button).
3. **Drop** PDF files onto the upload zone, or click to browse.
4. For each file:
   - **All pages** checkbox (checked by default) — includes every page from that file.
   - Uncheck it to enter a custom **page range** (e.g. `1-3, 5, 8-10`).
   - The pill on the right shows how many pages are selected.
5. Use the **↑ / ↓** arrows to reorder files.
6. Click **Merge & Download** — `merged.pdf` downloads automatically.

### Page range syntax

| Input              | Pages included          |
| ------------------ | ----------------------- |
| _(blank)_ or `all` | Every page              |
| `1-5`              | Pages 1 through 5       |
| `2, 4, 6`          | Pages 2, 4, and 6       |
| `1-3, 7, 10-12`    | Pages 1–3, 7, and 10–12 |

Page numbers are **1-indexed**. Out-of-range numbers are silently ignored.

---

## Project structure

```
.
├── app.py               # Flask app — routes and merge logic
├── requirements.txt     # Python dependencies
├── static/
│   ├── css/style.css    # Dark-theme design system
│   └── js/main.js       # Mobile navbar toggle
└── templates/
    ├── base.html        # Shared layout (navbar + footer)
    ├── index.html       # Landing page
    ├── merge.html       # PDF merger UI
    └── about.html       # About page
```

### API endpoints

| Method | Path          | Description                                 |
| ------ | ------------- | ------------------------------------------- |
| `GET`  | `/`           | Landing page                                |
| `GET`  | `/merge`      | Merger UI                                   |
| `GET`  | `/about`      | About page                                  |
| `POST` | `/api/upload` | Upload PDFs → returns `[{id, name, pages}]` |
| `POST` | `/api/merge`  | Merge pages → streams `merged.pdf`          |

Uploaded files are stored in the OS temp directory (`/tmp/pdfusion/`) for the duration of the session.
