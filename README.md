# AI Knowledge Assistant (Core Version)

A practical Python project connecting programming fundamentals with Generative AI and AI Agent concepts. This application answers questions using a local knowledge collection (`knowledge_base/`), maintains conversation history, processes multiple queries, and handles application errors gracefully.

## Project Features
- **Assistant Configuration:** Tracks model names, user settings, and application states using appropriate data types.
- **Query Routing & Cleaning:** Cleans user prompts and uses `if/elif/else` logic to route actions.
- **Simulated RAG & Search:** Searches local `.txt` files (`HR_Policy.txt`, `Project_Guidelines.txt`, `IT_FAQ.txt`) for keyword matches and returns structured responses.
- **Conversation History & Duplicates:** Stores session history in lists and tracks unique questions using a Python set.
- **Error Handling:** Gracefully handles missing files, invalid inputs, and unexpected exceptions without crashing.

## How to Run the Application
1. Ensure you have **Python 3.x** installed.
2. Clone this repository and navigate into the project directory.
3. Run the script using the following command:
   ```bash
   python main.py