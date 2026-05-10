# import json
# import requests

# def get_creds():
#     creds = dict()
#     creds['access_token'] = 'EAASfxUx9jmABO4Sf5TOEd4ut53HHV1k3CwnO2nzpMMoZAz2hXgttuiC96oFNKMK2abObrubhKH0FK28UCtcdTFAuyHu3etyHiLXPfYtxRfo1OxROmcDTWuQQb0IzqmUx7eD1SjLPXUZASLZCRQGti6e79KwcftJiIZBYCV7mFBxuZBwKK64WZCQ9ju2izbPIE3bzf8xw8vb6IJOW7aLXu8ZBZAOqirwZD'
#     creds['client_id'] = '1301569647513184'
#     creds['client_secret'] = '18fb172910924de3c994580243887a4b'
#     creds['graph_domain'] = 'https://graph.facebook.com/'
#     creds['graph_version'] = 'v21.0'
#     creds['endpoint_base'] = creds['graph_domain'] + creds['graph_version'] + '/'
#     creds['page_id'] = '459113823960446'  # Facebook Page ID
#     return creds

# def make_api_call(url, endpoint_params, debug='no'):
#     data = requests.get(url, params=endpoint_params)
#     response = dict()
#     response['url'] = url
#     response['endpoint_params'] = endpoint_params
#     response['endpoint_params_pretty'] = json.dumps(endpoint_params, indent=4)
#     response['json_data'] = json.loads(data.content)
#     response['json_data_pretty'] = json.dumps(response['json_data'], indent=4)

#     if debug == 'yes':
#         display_api_call_data(response)

#     return response

# def display_api_call_data(response):
#     print("\nURL: ")
#     print(response['url'])
#     print("\nEndpoint Params: ")
#     print(response['endpoint_params_pretty'])
#     print("\nResponse: ")
#     print(response['json_data_pretty'])

# def get_messages_from_page(params):
#     """
#     Get Instagram Messages via the Page
#     API Endpoint: https://graph.facebook.com/{page-id}/conversations
#     """
#     endpoint_params = dict()
#     endpoint_params['fields'] = 'senders,messages{message,from,to,created_time}'
#     endpoint_params['access_token'] = params['access_token']

#     url = params['endpoint_base'] + params['page_id'] + '/conversations'

#     return make_api_call(url, endpoint_params, params['debug'])

# params = get_creds()
# params['debug'] = 'yes'

# response = get_messages_from_page(params)

# print('\n\n\n\t\t\t >>>>>>>>>>>>>>>> MESSAGES >>>>>>>>>>>>>>>>\n')

# if 'data' in response['json_data']:
#     for convo in response['json_data']['data']:
#         print('\n\n------- Conversation -------\n')
#         for msg in convo['messages']['data']:
#             print(f"From: {msg['from']['id']}")
#             print(f"To: {msg['to']['data']}")
#             print(f"Message: {msg['message']}")
#             print(f"Created Time: {msg['created_time']}\n")
# else:
#     print("No messages found or permissions not granted.")


import requests
import json
from defines import make_api_call

def get_creds():
    return {
        'access_token': 'EAASfxUx9jmABO2nA6wZBdlf3uOZCZBxPlqvDeRBnWYgxqm6UfC7o4TLkrNdvGF0IemZAUvST4hsNH8BwQyme0yeixP3fShcDzJj254RtyFetOlbMIxx2ruRLQvfBgwZB3RdIqrHDp6ORxPVPRBO9ONBuDZCaPZCbF4VZBH4Lr0jhyUQ2rfQO0jZAilG8bjM7hk3dIaQZDZD',
        'instagram_account_id': '17841470887336984',  
        'page_id': '459113823960446',
        'graph_domain': 'https://graph.facebook.com/',
        'graph_version': 'v21.0',
        'endpoint_base': 'https://graph.facebook.com/v21.0/',
    }


def get_conversations(creds):
    url = f"{creds['endpoint_base']}{creds['page_id']}/conversations"
    params = {
        'access_token': creds['access_token'],
        'fields': 'participants,messages{message,from,to,created_time}'
    }
    return make_api_call(url, params, debug='yes')

def get_messages(conversation_id, creds):
    url = f"{creds['endpoint_base']}{conversation_id}/messages"
    params = {
        'access_token': creds['access_token'],
        'fields': 'message,from,to,created_time'
    }
    return make_api_call(url, params, debug='yes')


creds = get_creds()

# Get all conversations
conversations = get_conversations(creds)
if conversations and 'data' in conversations:
    for conversation in conversations['data']:
        print("\nParticipants:", conversation.get('participants'))
        print("Fetching messages...")
        messages = get_messages(conversation['id'], creds)
        # if messages and 'data' in messages:
        #     for message in messages['data']:
        #         print(f"From: {message['from']['id']} To: {message['to']['id']}")
        #         print(f"Message: {message['message']}")
        #         print(f"Time: {message['created_time']}")
else:
    print("No conversations found or permissions not granted.")


