import os
import json
from pathlib import Path

# ==========================================
# CONSTANTS & CONFIGURATION (Topics 1, 2, 9, 10)
# ==========================================
# Tuple for fixed supported models
SUPPORTED_MODELS = ("demo-simulation-model", "offline-keyword-engine")

# Dictionary for application configuration
app_config = {
    "app_name": "AI Knowledge Assistant",
    "model": SUPPORTED_MODELS[0],
    "temperature": 0.7,
    "max_tokens": 150,
    "user_name": "StudentUser",
    "memory_enabled": True
}

BASE_DIR = Path(__file__).resolve().parent
KNOWLEDGE_FOLDER = BASE_DIR / "knowledge_base"
CONVERSATION_FILE = BASE_DIR / "conversation_history.json"

# ==========================================
# FILE MANAGEMENT & SEARCH (Topics 8, 11, 12)
# ==========================================
def load_knowledge_files():
    """Reads TXT files from the knowledge_base folder with error handling."""
    kb_data = {}
    folder_path = KNOWLEDGE_FOLDER
    
    try:
        if not folder_path.exists():
            raise FileNotFoundError(f"The directory '{folder_path}' was not found.")
            
        for file_path in sorted(folder_path.iterdir()):
            if file_path.suffix.lower() == ".txt":
                with file_path.open("r", encoding="utf-8") as f:
                    kb_data[file_path.name] = f.read()
                    
        if not kb_data:
            print("[Warning] No .txt files found in knowledge_base folder.")
            
    except FileNotFoundError as e:
        print(f"[Error] {e}")
    except Exception as e:
        print(f"[Error] Unexpected error while loading files: {e}")
        
    return kb_data

def search_documents(query, kb_data):
    """Returns the best keyword-matched excerpt and source filename."""
    query_words = [word for word in normalize_question(query).split() if len(word) > 2]
    if not query_words:
        return "No matching information found in local knowledge documents.", "None"

    ignored_words = {
        "the", "and", "what", "when", "where", "which", "should", "does",
        "have", "can", "for", "not", "in", "my", "please", "about", "documents"
    }
    keywords = [word for word in query_words if word not in ignored_words] or query_words
    keywords = [word for word in keywords if word not in ignored_words]
    if not keywords:
        return "No matching information found in local knowledge documents.", "None"

    best_match = None
    best_score = 0

    for filename, content in kb_data.items():
        content_lower = content.lower()
        lines = [line.strip() for line in content.splitlines() if line.strip()]
        for index, line in enumerate(lines):
            line_lower = line.lower()
            score = sum(1 for word in keywords if word in line_lower)
            required_score = 1 if len(keywords) == 1 else 2
            if score >= required_score and score > best_score:
                best_score = score
                best_match = (line, filename)
                if index + 1 < len(lines):
                    continuation = lines[index + 1].strip()
                    best_match = (f"{line} {continuation}", filename)

    if best_match:
        return best_match
            
    return "No matching information found in local knowledge documents.", "None"

def normalize_question(question):
    """Normalizes whitespace and case for duplicate detection."""
    if not question:
        return ""
    return " ".join(question.lower().split())

# ==========================================
# PROMPT CLEANING & ROUTING (Topics 4, 7)
# ==========================================
def clean_prompt(raw_prompt):
    """Cleans leading/trailing whitespace and normalizes the prompt."""
    if not raw_prompt:
        return ""
    return " ".join(raw_prompt.strip().split())

# ==========================================
# RESPONSE GENERATION (Topics 3, 5, 9)
# ==========================================
def generate_response(question, kb_data):
    """Generates a structured response dictionary (Simulated RAG)."""
    cleaned_q = clean_prompt(question)
    
    if not cleaned_q:
        return {
            "status": "error",
            "answer": "Error: Question cannot be empty.",
            "source": "None",
            "tokens_used": 0
        }
        
    answer_text, source_file = search_documents(cleaned_q, kb_data)
    token_estimate = calculate_token_usage(cleaned_q, answer_text)
    
    response = {
        "status": "success",
        "answer": f"[Simulated Response] {answer_text}",
        "source": source_file,
        "tokens_used": token_estimate
    }
    
    return response

def summarize_document(kb_data):
    """Provides a basic summary of available documents."""
    if not kb_data:
        return "No documents available to summarize."
    
    summary_output = "--- Document Summaries ---\n"
    for filename, content in kb_data.items():
        word_count = len(content.split())
        summary_output += f"- File: {filename} | Total Words: {word_count}\n"
    return summary_output

def calculate_token_usage(question, answer):
    """Provides a deterministic estimated token usage count."""
    return len(question.split()) + len(answer.split())

def save_conversation(chat_history, file_path=CONVERSATION_FILE):
    """Persists conversation data as JSON and reports save failures."""
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(chat_history, f, indent=2, ensure_ascii=False)
        return True
    except (OSError, TypeError, ValueError) as error:
        print(f"[Error] Could not save conversation: {error}")
        return False

def load_conversation(file_path=CONVERSATION_FILE):
    """Loads and validates saved conversation JSON."""
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            print("[Error] Saved conversation data is invalid; expected a JSON list.")
            return []
        return data
    except json.JSONDecodeError as error:
        print(f"[Error] Saved conversation JSON is malformed: {error}")
        return []
    except (OSError, TypeError) as error:
        print(f"[Error] Could not load conversation: {error}")
        return []

def display_chat_history(chat_history):
    """Displays conversation history and the total question count."""
    print("\n--- CONVERSATION HISTORY ---")
    if not chat_history:
        print("No history recorded yet.")
        print("Total Questions Asked: 0")
        return

    for idx, record in enumerate(chat_history, 1):
        print(f"\n[Query {idx}]")
        print(f"Q: {record['request']['question']}")
        print(f"A: {record['response']['answer']}")
        print(f"Source: {record['response']['source']}")
    print(f"\nTotal Questions Asked: {len(chat_history)}")

# ==========================================
# MAIN INTERACTION LOOP (Topics 5, 8, 10, 12)
# ==========================================
def main():
    kb_data = load_knowledge_files()
    
    chat_history = load_conversation()
    unique_questions_set = set()
    duplicate_count = 0

    for record in chat_history:
        try:
            question = normalize_question(record["request"]["question"])
            if question:
                if question in unique_questions_set:
                    duplicate_count += 1
                else:
                    unique_questions_set.add(question)
        except (KeyError, TypeError):
            print("[Warning] Ignoring malformed conversation history entry.")
    
    print(f"\n========================================")
    print(f"  Welcome to {app_config['app_name']}! ")
    print(f"  Active Model: {app_config['model']}")
    print(f"========================================")
    
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Ask a question")
        print("2. Summarize documents")
        print("3. View conversation history")
        print("4. View application configuration")
        print("5. View unique questions statistics")
        print("6. Exit")
        
        choice = input("\nSelect an option (1-6): ").strip()
        
        if choice == "1":
            user_input = input("\nEnter your question: ")
            cleaned_input = clean_prompt(user_input)
            
            if not cleaned_input:
                print("[Error] Blank questions are not allowed.")
                continue
                
            normalized_q = normalize_question(cleaned_input)
            if normalized_q in unique_questions_set:
                duplicate_count += 1
                print("[Note] You have asked a similar question before!")
            else:
                unique_questions_set.add(normalized_q)
                
            request_data = {
                "user_id": app_config["user_name"],
                "model": app_config["model"],
                "question": cleaned_input,
                "temperature": app_config["temperature"]
            }
            
            response_data = generate_response(request_data["question"], kb_data)
            
            if response_data["status"] == "success":
                print(f"\nAnswer: {response_data['answer']}")
                print(f"Source: {response_data['source']}")
                print(f"Token Estimate: {response_data['tokens_used']}")
            else:
                print(f"\n[Error] {response_data['answer']}")
                
            chat_history.append({
                "request": request_data,
                "response": response_data
            })
            save_conversation(chat_history)
            
        elif choice == "2":
            print("\n" + summarize_document(kb_data))
            
        elif choice == "3":
            display_chat_history(chat_history)
            
        elif choice == "4":
            print("\n--- APPLICATION CONFIGURATION ---")
            for key, value in app_config.items():
                print(f"- {key}: {value}")
                
        elif choice == "5":
            print("\n--- UNIQUE QUESTIONS & STATS ---")
            print(f"- Total Unique Questions: {len(unique_questions_set)}")
            print(f"- Duplicate Questions Detected: {duplicate_count}")
            
        elif choice == "6":
            save_conversation(chat_history)
            print("\nExiting application. Have a great day!")
            break
            
        else:
            print("[Error] Invalid menu selection. Please choose a number between 1 and 6.")

if __name__ == "__main__":
    main()