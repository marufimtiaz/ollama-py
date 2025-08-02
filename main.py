import ollama

response = ollama.chat(
    model="mgo",  # Use a multimodal model like LLaVA
    messages=[
        {
            "role": "user",
            "content": "Hi",
            # "images": [
            #     "/home/maruf/Downloads/xray.jpg"
            # ],  # Direct path to the image
        },
    ],
    stream=True,  # Enable streaming if needed
)

for chunk in response:
    print(chunk["message"]["content"], end="", flush=True)
