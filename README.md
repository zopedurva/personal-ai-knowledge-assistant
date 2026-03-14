# Personal AI Knowledge Assistant

A Personal AI Knowledge Assistant built using Python, Streamlit, SQLite, and NLP.

## Features
- Add personal knowledge and notes
- Store notes in SQLite database
- Ask questions in natural language
- Retrieve best matching knowledge
- View and delete knowledge entries

## Tech Stack
- Python
- Streamlit
- SQLite
- scikit-learn
- nltk
- pandas

## How It Works
The application stores user knowledge in a database and uses TF-IDF vectorization with cosine similarity to match user questions with the most relevant stored content.

## Project Structure
personal-ai-knowledge-assistant/
- app.py
- assistant.py
- database.py
- requirements.txt
- README.md

## Installation
```bash
pip install -r requirements.txt
streamlit run app.py
