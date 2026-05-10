import json
import requests


def get_creds():
    creds = dict()
    creds['access_token'] = 'EAASfxUx9jmABO2DUlPAEZClU2vKTO7HIAImH0oUZCRAYJsdXaHRRqzJNhZAdhM7dHANJNTPcUzjcXB9IoB0fzg7mArD4sBn1nw1KOo1DpTSZBfAD2KqPhU5782exJL3Q51MSKzq6cKNt530flwKtDnaZCZC2mXN7wixWSauzkcNZCbWd9Wc2FFcRAblQZBbh7oPCHPJgdZAh25WG1ZBz2ZBem0ZD'
    creds['client_id'] = '1301569647513184'
    creds['client_secret'] = '18fb172910924de3c994580243887a4b'
    creds['instagram_token'] = 'EAAFw4kPLZCYQBOxxi9d7DdfyW63uWBJaBE8TT9T4I4J3U3b5Mt107M3f01l0Tq5ieuZCZCz5z6bWJCh8R8jjhqeX5oTZA9IBvSpuGZCCLBU02FKLm2pqZBf0zaf155kZBXkgQD2TRhkJYiZAVqkxOLZB1XJAUyO7Le8NHlfqZCtdurlDT9AkPhYgYZAYKvqupr1SXy2sgBfzAvfylJEww5UAbdtB47hSyNZB'

    creds['graph_domain'] = 'https://graph.facebook.com/'
    creds['graph_version'] = 'v21.0'
    creds['endpoint_base'] = creds['graph_domain'] + creds['graph_version'] + '/'
    creds['debug'] = 'no'
    creds['page_id'] = '459113823960446'
    creds['instagram_account_id'] = '17841470887336984'
    # creds['instagram_account_id'] = '17841407956012363' #prolab.academy id

    creds['ig_username'] = 'workspace.prolab'

    return creds


def make_api_call(url, endpoint_params, debug='no'):
    data = requests.get(url, endpoint_params)

    response = dict()
    response['url'] = url
    response['endpoint_params'] = endpoint_params
    response['endpoint_params_pretty'] = json.dumps(endpoint_params, indent=4)
    response['json_data'] = json.loads(data.content)
    response['json_data_pretty'] = json.dumps(response['json_data'], indent=4)

    if debug == 'yes':
        display_api_call_data(response)

    return response


def display_api_call_data(response):
    print("\nURL: ")
    print(response['url'])
    print("\nEndpoint Params: ")
    print(response['endpoint_params_pretty'])
    print("\nResponse: ")  # Fixed typo in "\Response"
    print(response['json_data_pretty'])
