import ollama

def test_ai():
    print("--- 🤖 Testing Ollama Connection ---")
    try:
        # This will pull the model if you don't have it, or just verify if it's there
        response = ollama.chat(model='functiongemma', messages=[
            {'role': 'user', 'content': 'Say hello!'}
        ])
        print("✅ AI Response:", response['message']['content'])
    except Exception as e:
        print(f"❌ Ollama Error: {e}")
        print("💡 Hint: Make sure the Ollama app is running in your system tray!")

if __name__ == "__main__":
    test_ai()
