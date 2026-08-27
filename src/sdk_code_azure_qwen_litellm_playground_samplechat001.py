import openai

client = openai.AzureOpenAI(
	api_key="sk-<your-virtual-key>",
	azure_endpoint="http://127.0.0.1:4000",
	api_version="2024-02-01"
)

import base64

# Helper function to encode images to base64
def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

# Example with text only
response = client.chat.completions.create(
    model="Qwen/Qwen3.8-2.4T-A95B",
    messages=[
    {
        "role": "user",
        "content": "Hi, I'm Mior, What can you do? Answer in 1 sentence"
    },
    {
        "role": "assistant",
        "content": "\n\nHi Mior, I can answer questions, help with writing, explain concepts, brainstorm ideas, and assist with problem-solving."
    }
]
)

print(response)

# Example with image or PDF (uncomment and provide file path to use)
# base64_file = encode_image("path/to/your/file.jpg")  # or .pdf
# response_with_file = client.chat.completions.create(
#     model="Qwen/Qwen3.8-2.4T-A95B",
#     messages=[
#         {
#             "role": "user",
#             "content": [
#                 {
#                     "type": "text",
#                     "text": "Your prompt here"
#                 },
#                 {
#                     "type": "image_url",
#                     "image_url": {
#                         "url": f"data:image/jpeg;base64,{base64_file}"  # or data:application/pdf;base64,{base64_file}
#                     }
#                 }
#             ]
#         }
#     ]
# )
# print(response_with_file)
