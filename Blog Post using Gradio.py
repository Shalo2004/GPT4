#Blog Post using Gradio

import subprocess

def generate_blog_post(outline):
    # If 'ollama' is not in your PATH, replace it with the full path to ollama.exe
    # For example: r"C:\Users\sharj\AppData\Local\Programs\Ollama\ollama.exe"
    ollama_executable = "ollama"

    command = [
        ollama_executable,
        "run", "qwen3-coder:480b-cloud",
        f"Create a detailed blog post based on the following outline:\n{outline}"
    ]

    try:
        result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8')
        if result.returncode == 0:
            return result.stdout.strip()
        else:
            return f"Error: {result.returncode} - {result.stderr.strip()}"
    except FileNotFoundError:
        return "Error: 'ollama' executable not found. Please ensure Ollama is installed and its path is added to the system PATH environment variable."
    except Exception as e:
        return f"Unexpected error: {str(e)}"

if __name__ == "__main__":
    user_outline = input("Please enter the outline for the blog post (use new lines for different sections):\n")
    blog_post = generate_blog_post(user_outline)
    print("\nGenerated Blog Post:\n")
    print(blog_post)
