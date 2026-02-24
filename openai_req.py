from openai import OpenAI
import user_config
client = OpenAI(api_key=user_config.openai_key)

def send_request(query):
    response = client.responses.create(
        model="gpt-5",
        reasoning={"effort": "low"},
        input=[
            
            {
                "role": "user",
                "content": query
            }
        ]
    )

    print(response.output_text)
