# Kababjees AI: Intelligent Restaurant Ordering and Reservation Agent

An AI chat assistant for **Kababjees Do Darya, Karachi**. It answers menu questions, takes food orders, books tables and records complaints.

> **University demo.** This project is not connected to Kababjees. No real orders or bookings are made. Use made-up customer details only.

## Contents
- [Features](#features)
- [Technology used](#technology-used)
- [How it works](#how-it-works)
- [Project structure](#project-structure)
- [What you need](#what-you-need)
- [How to run in Google Colab](#how-to-run-in-google-colab)
- [How to run on your computer](#how-to-run-on-your-computer)
- [Deploy on Streamlit Community Cloud](#deploy-on-streamlit-community-cloud)
- [Using the app](#using-the-app)
- [Agent tools](#agent-tools)
- [Data files](#data-files)
- [Business rules](#business-rules)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)
- [Limitations and future work](#limitations-and-future-work)

## Features
- **Restaurant questions:** dishes, prices, hours and policies.
- **Food ordering:** bill calculation, confirmation and a unique Order ID.
- **Table reservations:** table selection, no double booking and a Reservation ID.
- **Complaints:** recorded only for an order that exists.
- **Order and reservation lookup and cancellation.**
- **Languages:** the agent is instructed to reply in English, Urdu or Roman Urdu.
- **Web interface:** chat, searchable menu and a PIN-protected staff page.

## Technology used
| Part | Tool | Why it is used |
|---|---|---|
| Language | Python | All application code |
| Agent framework | PydanticAI | Connects the model to Python tools |
| Language model | Google Gemini | Understands messages and writes replies |
| Embeddings | `gemini-embedding-001` | Turns text into vectors for meaning-based search |
| Vector database | ChromaDB | Stores and searches the vectors |
| PDF and OCR | PyMuPDF, Tesseract | Read the image-based menu PDF |
| Storage | CSV files | Menu, orders, reservations, complaints |
| Interface | Streamlit | Web app |
| Testing | pytest | Checks the business rules |

If one Gemini model is busy, the agent tries the next one: `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite`, then `gemini-3.8-flash`.

## How it works
This is a **hybrid** design. Search handles meaning; Python handles exact values.

```mermaid
flowchart TD
    U[Customer] --> S[Streamlit chat]
    S --> A[PydanticAI agent]
    A <--> G[Google Gemini]
    A --> R[search_knowledge]
    R --> V[(ChromaDB)]
    A --> T[Python tools]
    T --> C[(CSV files)]
    P[Menu PDF] --> O[OCR text] --> V
    Q[Policies] --> V
```

1. The customer sends a message.
2. The agent sends it, with the chat history, to Gemini.
3. Gemini chooses a tool if one is needed.
4. For descriptions or policies, the four closest text pieces are retrieved from ChromaDB.
5. For prices, orders and bookings, Python reads or writes the CSV files.
6. Gemini writes the reply from the tool result.

Orders and bookings are saved only after the customer confirms. Python checks this, not just the prompt.

## Project structure
```text
kababjees-ai-agent/
├── app/
│   ├── __init__.py       Marks the folder as a Python package
│   ├── config.py         Settings, menu entries, policies, demo tables
│   ├── logic.py          Validation, bills, bookings, CSV storage
│   ├── rag.py            Embeddings and ChromaDB search
│   └── agent.py          Agent instructions, tools and chat function
├── knowledge_base/
│   ├── dodarya.pdf               Source menu
│   ├── extracted_menu.txt        Text read from the PDF by OCR
│   ├── menu.csv                  Item, category and price (used for bills)
│   └── restaurant_policies.txt   Hours, delivery and booking policies
├── tests/
│   └── test_logic.py     Automated business-rule tests
├── .streamlit/
│   └── config.toml       App colour theme
├── streamlit_app.py      Web interface (start here)
├── requirements.txt      Libraries to install
├── .gitignore            Files kept out of GitHub
└── README.md             This guide
```

Two folders are created while the app runs and are not uploaded: `database/` (customer records) and `vector_store/` (search index).

## What you need
- A Google account (for Colab and Drive)
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)
- A GitHub account
- A Streamlit Community Cloud account (for deployment)

**Libraries for running the app** are in `requirements.txt`: `pydantic-ai-slim[google]`, `google-genai`, `chromadb`, `streamlit`, `pandas`.

**Extra tools only for rebuilding the OCR text:** `tesseract-ocr`, `pymupdf`, `pytesseract`. **For tests:** `pytest`.

## How to run in Google Colab
The development notebook (`Kababjees_AI_Agent.ipynb`) is kept separately from this repository. To run the repository code in a new notebook:

1. Add `GOOGLE_API_KEY` under **Secrets** (key icon) and turn on notebook access.
2. Run:

```python
!git clone https://github.com/faraihunnisa-png/kababjees-ai-agent.git
%cd kababjees-ai-agent
!pip install -q -r requirements.txt
```

3. Restart the session if Colab asks, then run:

```python
%cd /content/kababjees-ai-agent
import os, sys
from google.colab import userdata
os.environ['GOOGLE_API_KEY'] = userdata.get('GOOGLE_API_KEY')
sys.path.insert(0, os.getcwd())

from app.agent import chat, Session
session, history = Session(), []
while (text := input('You: ').strip()).lower() not in ['quit', 'exit']:
    reply, history = await chat(text, session, history)
    print('Bot:', reply)
```

## How to run on your computer
Works on Linux or macOS. On Windows use WSL, because file locking uses `fcntl`.

```bash
git clone https://github.com/faraihunnisa-png/kababjees-ai-agent.git
cd kababjees-ai-agent
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GOOGLE_API_KEY="your-key"
export ADMIN_PIN="choose-a-pin"
streamlit run streamlit_app.py
```

Open the address shown in the terminal, usually `http://localhost:8501`.

## Deploy on Streamlit Community Cloud
1. Sign in at [share.streamlit.io](https://share.streamlit.io) with GitHub.
2. Choose **Create app** and select this repository, branch `main`.
3. Set the main file to `streamlit_app.py`.
4. Under **Advanced settings → Secrets**, add:

```toml
GOOGLE_API_KEY = "your-key"
ADMIN_PIN = "choose-a-pin"
```

5. Deploy, then test the chat, menu and staff pages.

Never commit API keys to GitHub.

## Using the app
| Page | Purpose |
|---|---|
| Chat | Ask questions, order, book, cancel, complain |
| Menu | Search dishes by name or category |
| Staff | View orders, reservations and complaints with the PIN |

**Example messages**
- "Which karahi options do you have?"
- "I want 2 Zinger Burgers delivered to DHA Phase 6."
- "Book a table for 4 tomorrow at 8 PM."
- "I have a complaint about my order."
- "Cancel my reservation."

The agent asks for any missing details. Reply `confirm` to save an order or booking.

## Agent tools
| Tool | What it does |
|---|---|
| `search_menu` | Finds items and exact prices |
| `search_knowledge` | Searches descriptions and policies by meaning |
| `preview_order` | Validates an order and calculates the bill |
| `place_order` | Saves a confirmed order |
| `preview_booking` | Checks table availability |
| `book_table` | Saves a confirmed booking |
| `get_order` | Shows an order (ID and email required) |
| `get_reservation` | Shows a reservation (ID and email required) |
| `cancel_record` | Cancels an order or reservation |
| `submit_complaint` | Records a complaint |

## Data files
| File | Columns |
|---|---|
| `orders.csv` | order_id, name, email, address, items, quantity, total, status, created_at |
| `reservations.csv` | reservation_id, name, email, date, start_time, party_size, table_no, status |
| `complaints.csv` | complaint_id, order_id, description, status, created_at |

`menu.csv` is created from `config.py` only if it does not exist. Edit `menu.csv` to correct a price. After changing the OCR text or policies, delete `vector_store/` so the search index is rebuilt.

## Business rules
| Rule | Value |
|---|---|
| Sales tax | 15% on food (printed on the menu) |
| Delivery fee | Rs 200 (demo) |
| Delivery areas | DHA and Clifton (demo) |
| Quantity per item | 1 to 20 |
| Booking start times | 4:30 PM to 11:30 PM |
| Booking length | 90 minutes |
| Party size | 1 to 10 |
| Tables | 8 tables with 2 to 10 seats (demo) |

**Example bill:** 2 Zinger Burgers = Rs 2,580 + SST Rs 387 + delivery Rs 200 = **Rs 3,167**.

Opening hours come from public web listings and should be confirmed with the restaurant. Menu prices were typed from the PDF and should be checked against it.

**Safety:** emails, dates and quantities are validated; records need a matching ID and email; API keys are read from the environment; off-topic requests are to be refused.

## Testing
```bash
pip install pytest
python -m pytest -q tests
```

| Test case | Expected | How it is checked |
|---|---|---|
| Menu price lookup | Zinger Burger Rs 1290 | Automated |
| 2 Zinger Burgers to DHA | Total Rs 3167 | Automated |
| Dish not on menu | Rejected | Automated |
| Quantity 0 | Rejected | Automated |
| Invalid email | Rejected | Automated |
| Past booking date | Rejected | Automated |
| Double booking | Rejected | Automated |
| Complaint with wrong Order ID | Rejected | Automated |
| Off-topic question | Polite refusal | Manual, in chat |

## Troubleshooting
| Problem | Solution |
|---|---|
| `503 UNAVAILABLE` | Gemini is busy. Wait a minute and retry |
| `429` error | Free usage limit reached. Wait, or check limits in AI Studio |
| `No module named 'app'` | Run from the project folder |
| `SecretNotFoundError` | Add the secret and enable notebook access |
| Staff page is empty | Enter the correct `ADMIN_PIN` |

## Limitations and future work
- Not connected to real restaurant ordering, tables or stock.
- Allergen information is not verified.
- CSV records can be lost when the cloud app restarts.
- The free Gemini tier has usage limits.

Possible improvements: a permanent database, email confirmations, order modification and verified allergen data.

<!-- To add screenshots: upload images to a screenshots folder, then add lines like
## Screenshots
![Chat page](screenshots/chat.png)
-->
