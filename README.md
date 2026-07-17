# CT200 Manual Comparison API

## Overview

This project parses two versions of the CT200 user manual, reconstructs the document hierarchy, extracts section content, compares both versions, and exposes the comparison through a FastAPI backend.

---

## Features

- Parse PDF manuals using PyMuPDF
- Extract numbered headings
- Reconstruct document hierarchy
- Extract content under each section
- Export structured JSON
- Compare two manual versions
- Detect:
  - Added sections
  - Removed sections
  - Modified sections
- FastAPI backend
- Interactive Swagger documentation

---

## Project Structure

```
.
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── CT200_v1.pdf
├── CT200_v2.pdf
├── v1_output.json
├── v2_output.json
└── comparison.json
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run the Parser

```bash
python main.py
```

This generates:

- `v1_output.json`
- `v2_output.json`
- `comparison.json`

---

## Run the API

```bash
uvicorn app:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### GET /

Returns a welcome message.

### GET /compare

Returns comparison results containing:

- Added Sections
- Removed Sections
- Modified Sections

---

## Technologies Used

- Python
- PyMuPDF
- FastAPI
- JSON

---

## Future Improvements

- SQLite database integration
- MongoDB support
- LLM-powered summaries
- Semantic comparison of sections
- OCR support for scanned PDFs