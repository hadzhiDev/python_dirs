from defines import get_creds, make_api_call


def get_long_lived_access_token(params):
    """Get long lived access token

    API Endpoint
        https://graph.facebook.com/{graph-api-version}/oauth/access_token?grant_type=fb_exchange_token&
        client_id={api-id}&client_secret={app-secret}&fb_exchange_token={your-access-token

    Returns:
        object: data from endpoint
    """

    endpoint_params = dict()
    endpoint_params['grant_type'] = 'fb_exchange_token'
    endpoint_params['client_id'] = params['client_id']
    endpoint_params['client_secret'] = params['client_secret']
    endpoint_params['fb_exchange_token'] = params['access_token']

    url = params['endpoint_base'] + 'oauth/access_token'

    return make_api_call(url, endpoint_params, params['debug'])


params = get_creds()
params['debug'] = 'yes'
response = get_long_lived_access_token(params)

print("\n ---- Access Token Info ---- \n")
print("Access Token: ")
print(response['json_data']['access_token'])