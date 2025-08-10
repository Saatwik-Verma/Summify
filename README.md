
# SUMMIFY: An AI-Powered YouTube Notes Generator 🎥📝

Welcome to the YouTube Notes Generator!  
This repository contains the complete code for a **multi-language YouTube video summarization tool** powered by **Google Gemini (gemini-2.5-flash-lite)** and the **YouTube Transcript API**.  
The project aims to provide users with instant, editable, and exportable summaries of YouTube videos in various formats and styles.

#### Created by Saatwik Verma
---

## Table of Contents

- [Repository Structure](#repository-structure)
- [Installation and Setup](#installation-and-setup)
- [Usage](#usage)
  - [Generating Summaries](#generating-summaries)
  - [Exporting Summaries](#exporting-summaries)
- [Features](#features)
- [Contributing](#contributing)
- [Acknowledgements](#acknowledgements)

---

## Repository Structure

```

youtube-notes-generator/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies list
├── fonts/                 # Font files (for PDF export, e.g., DejaVuSans.ttf)
├── README.md              # This file
└── .env                   # API keys (Google API Key for Gemini)

````

---

## Installation and Setup

### Prerequisites

Before you begin, ensure you have the following installed:
- **Python 3.8+**
- **pip** (Python package manager)
- **Git**

### Step-by-Step Setup

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/your-username/youtube-notes-generator.git
   cd youtube-notes-generator


2. **Create a Virtual Environment (Recommended)**

   ```bash
   python -m venv venv
   ```

   Activate it:

   * Unix/macOS:

     ```bash
     source venv/bin/activate
     ```
   * Windows:

     ```bash
     venv\Scripts\activate
     ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set Environment Variables**
   Create a `.env` file in the project root and add your **Google API Key**:

   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

---

## Usage

### Generating Summaries

1. Run the Streamlit app:

   ```bash
   streamlit run app.py
   ```
2. Paste any valid YouTube link into the input field.
3. Select:

   * The language for your summary (multi-language support included).
   * The style: Bullet Points or Paragraph.
4. Click **Generate Summary** to see results.

### Exporting Summaries

* Edit your generated summary directly in the text area.
* Click **Download as PDF** to export your edited notes.

---

## Features

* **Multi-language summarization** — Supports 10+ languages using YouTube Transcript translations.
* **Style selection** — Bullet points or paragraph summaries.
* **Editable notes** — Edit AI-generated notes before export.
* **PDF export** — Download clean, formatted notes.
* **Google Gemini AI** — Uses `gemini-2.5-flash-lite` for high-quality summarization.

---

## Contributing

Contributions are welcome!
You can help by:

* Adding new features (e.g., DOCX export, theme options).
* Improving the summarization prompts.
* Extending language support.

---


## Acknowledgements

* [Google Generative AI](https://ai.google/) — For the Gemini API.
* [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) — For fetching and translating YouTube transcripts.
* [Streamlit](https://streamlit.io) — For the web app interface.

