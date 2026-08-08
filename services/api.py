import requests

API_URL = "https://whatsapp-agent-production-ba6d.up.railway.app/api/v1/chat/"
wa_number = "233551234567"

def chat_with_agent(thread_id: str, message: str) -> str:
    try:
        response = requests.post(
            API_URL,
            json={
                "thread_id": thread_id,
                "message": message
            },
            timeout=60,
        )

        response.raise_for_status()

        data = response.json()

        return data["response"]

    except requests.Timeout:
        return "The agent took too long to respond. Please try again."

    except requests.RequestException:
        return "I couldn't connect to the agent. Please try again."

    except (ValueError, KeyError):
        return "The agent returned an unexpected response."
    

if __name__ == "__main__":
    response = chat_with_agent(wa_number, 'Hi')
    print(response)