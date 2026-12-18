from openai import OpenAI

# Connect to the local LM Studio server.
client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)

# Send a test request to the local model.
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Reply with exactly: Python SDK connection successful."
        }
    ],
    temperature=0,
    max_tokens=512
)

# Display the model response.
print(response.choices[0].message.content)