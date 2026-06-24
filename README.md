# AI Plagiarism Checker

An AI-powered plagiarism detection system developed using Python, Sentence-BERT, and Tkinter. This application compares PDF, DOCX, and TXT documents using semantic similarity analysis instead of simple keyword matching, enabling more accurate plagiarism detection.

---

## Features

- Semantic similarity detection using Sentence-BERT
- PDF document support
- DOCX document support
- TXT file support
- Sentence-level plagiarism analysis
- Similarity percentage calculation
- Risk classification (Low / Medium / High)
- Matched sentence identification
- Interactive similarity visualization using Matplotlib
- Modern dark-themed GUI using ttkbootstrap
- CSV report export
- PDF report generation

---

## Technology Stack

### Programming Language

- Python

### Artificial Intelligence

- Sentence Transformers
- Sentence-BERT (all-MiniLM-L6-v2)

### Machine Learning

- Scikit-Learn
- Cosine Similarity

### GUI Framework

- Tkinter
- ttkbootstrap

### Document Processing

- PyPDF2
- python-docx

### Data Handling

- Pandas

### Visualization

- Matplotlib

### Reporting

- ReportLab

---

## Project Architecture

```text
User Documents
       │
       ▼
Document Loader
(PDF / DOCX / TXT)
       │
       ▼
Text Extraction
       │
       ▼
Sentence Segmentation
       │
       ▼
Sentence-BERT Embedding
       │
       ▼
Cosine Similarity Analysis
       │
       ▼
Plagiarism Detection
       │
       ▼
Visualization & Reports
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/AnuragYadav12/AI-Plagiarism-Checker.git
cd AI-Plagiarism-Checker
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python plagiarism_checker.py
```

---

## Supported File Formats

| Format | Supported |
| ------ | --------- |
| PDF    | Yes       |
| DOCX   | Yes       |
| TXT    | Yes       |

---

## Output

The system provides:

- Similarity Percentage
- Risk Level
- Matched Sentences
- Word Statistics
- Similarity Visualization
- CSV Export
- PDF Report

---

## Example Risk Levels

| Similarity | Risk   |
| ---------- | ------ |
| 0% - 29%   | Low    |
| 30% - 69%  | Medium |
| 70% - 100% | High   |

---

## Future Enhancements

- Highlight plagiarized text directly in documents
- Multi-document comparison
- Drag and drop file upload
- Cloud database integration
- Web-based version using Flask/Streamlit
- Advanced transformer models
- Real-time plagiarism monitoring

---

## Author

**Anurag Yadav**

M.Tech (Computer Science & Engineering - AI & ML)

Dibrugarh University, Assam, India

GitHub: https://github.com/AnuragYadav12

LinkedIn: https://linkedin.com/in/anurag-yadav-16198a1ba

---

## License

This project is licensed under the MIT License.

Copyright (c) 2026 Anurag Yadav

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software.
