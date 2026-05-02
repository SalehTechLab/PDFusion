import io
import os
import tempfile
import uuid

from flask import Flask, jsonify, render_template, request, send_file
from PyPDF2 import PdfReader, PdfWriter

app = Flask(__name__)
app.secret_key = os.urandom(24)

UPLOAD_DIR = os.path.join(tempfile.gettempdir(), "pdfusion")
os.makedirs(UPLOAD_DIR, exist_ok=True)


def parse_page_ranges(range_str: str, total_pages: int) -> list[int]:
    """Parse '1-3, 5, 7-9' into a deduplicated 0-indexed page list."""
    s = range_str.strip().lower()
    if not s or s == "all":
        return list(range(total_pages))

    pages: list[int] = []
    seen: set[int] = set()

    for part in s.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, _, b = part.partition("-")
            start = int(a.strip()) - 1
            end = int(b.strip()) - 1
            start = max(0, min(start, total_pages - 1))
            end = max(0, min(end, total_pages - 1))
            for i in range(start, end + 1):
                if i not in seen:
                    seen.add(i)
                    pages.append(i)
        else:
            idx = int(part) - 1
            if 0 <= idx < total_pages and idx not in seen:
                seen.add(idx)
                pages.append(idx)

    return pages


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/merge")
def merge():
    return render_template("merge.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/api/upload", methods=["POST"])
def upload():
    """Save uploaded PDFs to temp dir, return [{id, name, pages}]."""
    results = []
    for file in request.files.getlist("files"):
        if not file.filename.lower().endswith(".pdf"):
            continue
        file_id = str(uuid.uuid4())
        path = os.path.join(UPLOAD_DIR, f"{file_id}.pdf")
        file.save(path)
        try:
            page_count = len(PdfReader(path).pages)
        except Exception:
            os.remove(path)
            continue
        results.append({"id": file_id, "name": file.filename, "pages": page_count})
    return jsonify(results)


@app.route("/api/merge", methods=["POST"])
def do_merge():
    """Merge selected pages from previously uploaded PDFs and stream the result."""
    items = request.get_json()
    if not items:
        return jsonify({"error": "No files provided"}), 400

    writer = PdfWriter()

    for item in items:
        path = os.path.join(UPLOAD_DIR, f"{item['id']}.pdf")
        if not os.path.exists(path):
            return jsonify({"error": f"File missing: {item['name']}. Please re-upload."}), 400
        try:
            reader = PdfReader(path)
            indices = parse_page_ranges(item.get("range", ""), item["pages"])
            if not indices:
                return jsonify({"error": f"No valid pages selected for: {item['name']}"}), 400
            for idx in indices:
                writer.add_page(reader.pages[idx])
        except ValueError as exc:
            return jsonify({"error": f"Invalid page range for {item['name']}: {exc}"}), 400
        except Exception as exc:
            return jsonify({"error": str(exc)}), 500

    if len(writer.pages) == 0:
        return jsonify({"error": "No pages selected across all files"}), 400

    buf = io.BytesIO()
    writer.write(buf)
    buf.seek(0)

    return send_file(
        buf,
        mimetype="application/pdf",
        as_attachment=True,
        download_name="merged.pdf",
    )


if __name__ == "__main__":
    app.run(debug=True)
