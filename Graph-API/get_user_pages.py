from defines import make_api_call, get_creds


def get_user_pages_func(params):
    """Get Facebook pages for a user

    API Endpoint:
        https://graph.facebook.com/{graph-api-version}/me/accounts?&access_token={access-token}

    Returns:
        objects: data from the endpoint
    """
     
    endpoint_params = dict()
    endpoint_params['access_token'] = params['access_token']

    url = params['endpoint_base'] + 'me/accounts'

    return make_api_call(url, endpoint_params, params['debug'])


params = get_creds()
params['debug'] = 'yes' 
response = get_user_pages_func(params)

# print("\n ---- Facebook Page Info ---- \n")
# print("Page Name:")
# print(response['json_data']['data'][0]['name'])
# print("\nPage Category:")
# print(response['json_data']['data'][0]['category'])
# print("\nPage ID:")
# print(response['json_data']['data'][0]['id'])
