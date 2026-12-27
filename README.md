# Kababjees AI
Restaurant agent: PydanticAI + Gemini, RAG (OCR, Gemini embeddings, ChromaDB) and Python tools over CSV.

## Setup
1. `pip install -r requirements.txt`
2. Set `GOOGLE_API_KEY` (and `ADMIN_PIN`) as environment variables or Streamlit secrets.
3. `streamlit run streamlit_app.py`

## Architecture
```mermaid
flowchart TD
U[Customer] --> S[Streamlit] --> A[PydanticAI agent]
A <--> G[Gemini]
A --> R[ChromaDB search]
A --> T[Python tools] --> C[CSV files]
```

## Test cases
| Case | Expected | Result |
|---|---|---|
| 2 Zinger Burgers to DHA | Total Rs 3167 | |
| Dish not on menu | Rejected | |
| Quantity 0 | Rejected | |
| Invalid email | Rejected | |
| Past date | Rejected | |
| Double booking | Rejected | |
| Wrong Order ID | Complaint rejected | |
| Off-topic question | Polite refusal | |

## Limits
Delivery areas, fee, tables and reservation rules are demo assumptions. CSV data is lost when the cloud app restarts.

## Screenshots
