import ollama

# Define the model and prompt
model = "qwen2.5:7b"
prompt = "In the Druglib.com dataset, what benefits and side effects did the patient who reported quitting smoking without physical withdrawal experience when taking Chantix?"

# Prepare the message
messages = [
    {"role": "user", "content": prompt}
]

# Call the local LLM
response = ollama.chat(model=model, messages=messages)

# Display the generated response
print(response.message.content)