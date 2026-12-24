import os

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

# ==========================================
# FILE MANAGEMENT & SEARCH (Topics 8, 11, 12)
# ==========================================
def load_knowledge_files():
    """Reads TXT files from the knowledge_base folder with error handling."""
    kb_data = {}
    folder_path = "knowledge_base"
    
    try:
        if not os.path.exists(folder_path):
            raise FileNotFoundError(f"The directory '{folder_path}' was not found.")
            
        files = os.listdir(folder_path)
        for file_name in files:
            if file_name.endswith(".txt"):
                file_path = os.path.join(folder_path, file_name)
                with open(file_path, "r", encoding="utf-8") as f:
                    kb_data[file_name] = f.read()
                    
        if not kb_data:
            print("⚠️ Warning: No .txt files found in knowledge_base folder.")
            
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error while loading files: {e}")
        
    return kb_data

def search_documents(query, kb_data):
    """Searches knowledge base files for keyword matches and returns an excerpt."""
    query_lower = query.lower()
    for filename, content in kb_data.items():
        if any(word in content.lower() for word in query_lower.split()):
            lines = content.split('\n')
            snippet = lines[1] if len(lines) > 1 else content[:150]
            return snippet, filename
            
    return "No matching information found in local knowledge documents.", "None"

# ==========================================
# PROMPT CLEANING & ROUTING (Topics 4, 7)
# ==========================================
def clean_prompt(raw_prompt):
    """Cleans leading/trailing whitespace and normalizes the prompt."""
    if not raw_prompt:
        return ""
    return raw_prompt.strip()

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
    token_estimate = len(cleaned_q.split()) + len(answer_text.split())
    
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
        summary_output += f"• File: {filename} | Total Words: {word_count}\n"
    return summary_output

# ==========================================
# MAIN INTERACTION LOOP (Topics 5, 8, 10, 12)
# ==========================================
def main():
    kb_data = load_knowledge_files()
    
    chat_history = []
    unique_questions_set = set()
    duplicate_count = 0
    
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
                print("❌ Error: Blank questions are not allowed.")
                continue
                
            normalized_q = cleaned_input.lower()
            if normalized_q in unique_questions_set:
                duplicate_count += 1
                print("ℹ️ Note: You have asked a similar question before!")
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
                print(f"\n💡 Answer: {response_data['answer']}")
                print(f"📄 Source: {response_data['source']}")
                print(f"🔢 Token Estimate: {response_data['tokens_used']}")
            else:
                print(f"\n❌ {response_data['answer']}")
                
            chat_history.append({
                "request": request_data,
                "response": response_data
            })
            
        elif choice == "2":
            print("\n" + summarize_document(kb_data))
            
        elif choice == "3":
            print("\n--- CONVERSATION HISTORY ---")
            if not chat_history:
                print("No history recorded yet.")
            else:
                for idx, record in enumerate(chat_history, 1):
                    print(f"\n[Query {idx}]")
                    print(f"Q: {record['request']['question']}")
                    print(f"A: {record['response']['answer']}")
                    print(f"Source: {record['response']['source']}")
            print(f"Total Questions Asked: {len(chat_history)}")
            
        elif choice == "4":
            print("\n--- APPLICATION CONFIGURATION ---")
            for key, value in app_config.items():
                print(f"• {key}: {value}")
                
        elif choice == "5":
            print("\n--- UNIQUE QUESTIONS & STATS ---")
            print(f"• Total Unique Questions: {len(unique_questions_set)}")
            print(f"• Duplicate Questions Detected: {duplicate_count}")
            
        elif choice == "6":
            print("\nExiting application. Have a great day!")
            break
            
        else:
            print("❌ Invalid menu selection. Please choose a number between 1 and 6.")

if __name__ == "__main__":
    main()