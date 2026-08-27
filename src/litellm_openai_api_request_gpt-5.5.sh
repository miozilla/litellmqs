curl -X POST \
  https://api.openai.com/v1/ \
  -H 'Authorization: ********' \
  -H 'Content-Type: application/json' \
  -d '{
  {
    "model": "gpt-5.5",
    "messages": [
      {
        "role": "user",
        "content": "Hey how's it going?"
      }
    ],
    "max_completion_tokens": 16
  }
  }'