import requests
import json

def get_creds():
    """
    Get Instagram Graph API credentials.
    """
    return {
        'access_token': 'EAASfxUx9jmABO2DUlPAEZClU2vKTO7HIAImH0oUZCRAYJsdXaHRRqzJNhZAdhM7dHANJNTPcUzjcXB9IoB0fzg7mArD4sBn1nw1KOo1DpTSZBfAD2KqPhU5782exJL3Q51MSKzq6cKNt530flwKtDnaZCZC2mXN7wixWSauzkcNZCbWd9Wc2FFcRAblQZBbh7oPCHPJgdZAh25WG1ZBz2ZBem0ZD',
        'instagram_account_id': '17841470887336984',  # Replace with your Instagram account ID
        'graph_domain': 'https://graph.facebook.com/',
        'graph_version': 'v21.0',
        'endpoint_base': 'https://graph.facebook.com/v21.0/',
    }

def make_api_call(url, params, method="GET", debug=False):
    """
    Makes an API call to the Instagram Graph API.
    """
    headers = {'Content-Type': 'application/json'}
    if method == "GET":
        response = requests.get(url, params=params, headers=headers)
    elif method == "POST":
        response = requests.post(url, data=json.dumps(params), headers=headers)
    else:
        raise ValueError("Invalid HTTP method.")

    response_data = response.json()

    if debug:
        print("\nURL:", url)
        print("Response:", json.dumps(response_data, indent=4))

    return response_data

def get_conversations(creds):
    """
    Get all Instagram conversations.
    """
    url = f"{creds['endpoint_base']}{creds['instagram_account_id']}/conversations"
    params = {'access_token': creds['access_token']}
    return make_api_call(url, params, debug=True)

def get_messages(conversation_id, creds):
    """
    Get messages in a specific Instagram conversation.
    """
    url = f"{creds['endpoint_base']}{conversation_id}/messages"
    params = {'access_token': creds['access_token']}
    return make_api_call(url, params, debug=True)

def send_message(creds, recipient_id, message_text):
    """
    Send a message via Instagram Direct.
    """
    url = f"{creds['endpoint_base']}me/messages"
    params = {
        "access_token": creds['access_token'],
        "message": json.dumps({"text": message_text}),
        "recipient": json.dumps({"id": recipient_id}),
    }
    return make_api_call(url, params, method="POST", debug=True)

# Main execution
creds = get_creds()

# Fetch conversations
conversations = get_conversations(creds)
if 'data' in conversations:
    for convo in conversations['data']:
        print("\nConversation ID:", convo['id'])
        print("Fetching messages...")
        messages = get_messages(convo['id'], creds)
        if 'data' in messages:
            for msg in messages['data']:
                print(f"From: {msg['from']['id']}, To: {msg['to']['id']}, Message: {msg['message']}")

# Example: Sending a message
recipient_id = "RECIPIENT_ID_HERE"  # Replace with the recipient's ID
message_text = "Hello from Instagram API!"
send_message(creds, recipient_id, message_text)
