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
   #	Python Topic	Where it appears in my main.py code
1	Variables	Used for configuration, paths, prompts, and counters (folder_path, choice, duplicate_count).
2	Data types	Strings (app_name), integers (max_tokens, duplicate_count), floats (temperature), Booleans (memory_enabled).
3	Operators	Used in token estimation calculations (len(cleaned_q.split()) + len(answer_text.split())).
4	If-else	Used for menu selection routing (if choice == "1":, etc.) and intent/error checks.
5	Loops	while True: loop in main() for continuous user interaction; for loops for scanning files and history.
6	Functions	Modular code broken into load_knowledge_files(), search_documents(), clean_prompt(), etc.
7	Strings	String manipulation methods like .strip(), .lower(), .split(), and f-strings for formatting output.
8	Lists	chat_history list of dictionaries storing past questions and responses.
9	Dictionaries	app_config, structured request dictionaries, and structured response dictionaries (response_data).
10	Tuples & Sets	SUPPORTED_MODELS (Tuple for fixed options) and unique_questions_set (Set for duplicate tracking).
11	File handling	open(), reading TXT files with utf-8 encoding, and closing them safely via with.
12	Exception handling	try-except blocks handling FileNotFoundError and unexpected errors when loading knowledge files