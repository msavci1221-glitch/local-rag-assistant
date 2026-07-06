from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:51566/v1",
    api_key="dummy"
)

try:
    response = client.chat.completions.create(
        model="phi-4-mini-instruct-openvino-gpu:2",
        messages=[
            {
                "role": "user",
                "content": "Merhaba"
            }
        ]
    )

    print(response)

except Exception as e:
    print(type(e))
    print(e)

    if hasattr(e, "response") and e.response is not None:
        print("Response body:")
        print(e.response.text)