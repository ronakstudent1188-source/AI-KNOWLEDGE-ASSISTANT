# AI Knowledge Assistant (Core Version)

A practical Python project connecting programming fundamentals with Generative AI and AI Agent concepts. This application answers questions using a local knowledge collection (`knowledge_base/`), maintains conversation history, processes multiple queries, and handles application errors gracefully.

## Project Features
- **Assistant Configuration:** Tracks model names, user settings, and application states using appropriate data types.
- **Query Routing & Cleaning:** Cleans user prompts and uses `if/elif/else` logic to route actions.
- **Simulated RAG & Search:** Searches local `.txt` files (`HR_Policy.txt`, `Project_Guidelines.txt`, `IT_FAQ.txt`) for keyword matches and returns structured responses.
- **Conversation History & Duplicates:** Stores session history in lists and tracks unique questions using a Python set.
- **Conversation Persistence:** Saves and reloads validated conversation data from `conversation_history.json`.
- **Accurate Search Excerpts:** Finds relevant lines and includes associated answer text plus a source filename.
- **Error Handling:** Gracefully handles missing files, invalid inputs, and unexpected exceptions without crashing.

## How to Run the Application
1. Ensure you have **Python 3.x** installed.
2. Clone this repository and navigate into the project directory.
3. Run the script using the following command:
   ```bash
   python main.py
   ```

## Sample Questions and Observed Results

| Question | Observed Source | Expected Behavior |
|---|---|---|
| What is the annual leave policy? | `HR_Policy.txt` | Returns the annual leave entitlement and advance-request requirement. |
| How do I reset my VPN password? | `IT_FAQ.txt` | Returns the internal security portal and helpdesk fallback. |
| How should I reboot a crashing laptop? | `IT_FAQ.txt` | Returns reboot and support-ticket guidance. |
| Are USB drives allowed? | `IT_FAQ.txt` | Returns the encrypted USB policy. |
| What are the project coding guidelines? | `Project_Guidelines.txt` | Returns modularity and PEP 8 guidance. |

Leave the question text blank to verify validation. Repeat a question with different spacing or capitalization to verify duplicate detection.

## Python Topic Mapping

| Python Topic | Where It Appears |
|---|---|
| 1 | Variables | Configuration, paths, prompts, menu choices, and counters. |
| 2 | Data types | Strings, integers, floats, and the Boolean memory setting. |
| 3 | Operators | Token estimates and keyword match counts. |
| 4 | If/Else | Menu routing, validation, duplicate checks, and status checks. |
| 5 | Loops | Main interaction loop and knowledge/history processing. |
| 6 | Functions | `load_knowledge_files`, `search_documents`, `clean_prompt`, `generate_response`, `summarize_document`, `save_conversation`, `calculate_token_usage`, and `display_chat_history`. |
| 7 | Strings | Cleaning, normalization, keyword matching, and formatted output. |
| 8 | Lists | Conversation history and document collections. |
| 9 | Dictionaries | Application configuration and structured request/response data. |
| 10 | Tuples and Sets | `SUPPORTED_MODELS` tuple and normalized duplicate-question set. |
| 11 | File handling | UTF-8 TXT reads and validated JSON conversation persistence. |
| 12 | Exception handling | Missing files, blank input, invalid menu choices, malformed JSON, and save/load errors. |