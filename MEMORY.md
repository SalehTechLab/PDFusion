Small prompt:
Build a Flask-based, privacy-first PDF merging web app that runs locally (no file uploads to external servers). Create a modern, responsive UI with a clean layout and a navbar (Home, Merge, About). The interface should allow users to upload multiple PDF files and, for each file, choose how pages are selected using either an “All Pages” checkbox or a custom page range input (e.g., 1-3, 5, 7-9). Implement backend functionality to parse and validate the page ranges, handle multiple PDFs with different selections, and merge the chosen pages in the exact order defined by the user. After processing, generate a single merged PDF and provide a download button, with an optional preview or summary of selected pages before merging.

Detail prompt:
Build a Flask web app called [App Name] that [one-sentence description of the
core function].

## Stack

- Backend: Flask (Python 3.x)
- Frontend: Jinja2 templates, vanilla JS, plain CSS (no frameworks)
- Key library: [e.g. PyPDF2 for PDF processing]
- No database needed / use SQLite for [describe data]

## UI

- Theme: dark, modern — deep background (#0f0f13), purple accent (#7c6fff),  
  card-based layout
- Fixed navbar with logo, nav links, and a CTA button; mobile hamburger menu
- Google Font: Inter
- Responsive down to mobile

## Pages & routes

- GET / → landing page with hero section, feature grid, CTA banner
- GET /[feature] → main tool page
- GET /about → about page
- POST /api/[action] → JSON API endpoint that [describe what it does]
- POST /api/[action] → returns a file download / JSON result

## Core feature behaviour

[Describe the exact user flow step by step, e.g.:]

1. User drops or picks files → auto-upload to /api/upload → server returns  
   metadata (e.g. page count)
2. For each file, user can [configure something per-file] with live validation
3. User clicks submit → POST to /api/[action] → file downloads automatically
4. Show a success banner with summary stats after download

## UI components to include

- Drag-and-drop upload zone (also clickable to browse)
- Per-item controls: reorder (↑↓), remove, [any per-item input like page range

* checkbox]

- Live validation feedback on inputs (green/red border + status pill)
- Loading spinners on async actions
- Success/error banners inline (no alert() dialogs)

## File structure

project/  
 ├── app.py  
 ├── requirements.txt
├── README.md
├── static/js/main.js  
 └── templates/  
 ├── base.html (shared navbar + footer)  
 ├── index.html  
 ├── [feature].html  
 └── about.html

## Deliverables

- Working app I can run with `python3 app.py`
- README with prerequisites, install steps, usage, page-range syntax (or
  equivalent), and API table
- Install dependencies and start the server, verify it returns 200 before  
  reporting done

---

The parts that matter most:

- Exact user flow — the more precise you are about the step-by-step
  interaction, the less guessing I do
- Per-item behaviour — anything that repeats per file/record (checkboxes,
  inputs, reordering) needs to be spelled out, otherwise I pick a simpler default
- API shape — saying "returns metadata, then a second call downloads the file"
  prevents me from trying to do it all in one round-trip
- "Verify it works before reporting done" — keeps me from handing you broken
  scaffolding
