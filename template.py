import os

# Define folder and file structure
structure = {
    "data": [],
    "docs": [],
    ".github/workflows": [],
    "llm": ["cohere_model.py"],
    "qa_builder": ["paper_generator.py", "utils.py"],
    "prompts": ["question_prompt.txt"],
    "config": ["settings.py"],
    "": ["app.py", "requirements.txt", "README.md", "Dockerfile",]
}

def create_structure():
    for folder, files in structure.items():
        if folder:
            os.makedirs(folder, exist_ok=True)
        for file in files:
            file_path = os.path.join(folder, file) if folder else file
            if not os.path.exists(file_path):
                with open(file_path, "w") as f:
                    f.write("")  # Create empty file

if __name__ == "__main__":
    create_structure()
    print("Project structure created.")
