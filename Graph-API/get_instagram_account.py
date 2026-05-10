from defines import make_api_call, get_creds


def get_instagram_account_func(params):
    """Get Instagram Account

    API Endpoint:
        https://graph.facebook.com/{graph-api-version}/{page-id}?&access_token={your-access-token}&
        fields=instagram_business_account

    Returns:
        objects: data from the endpoint
    """

    endpoint_params = dict()
    endpoint_params['access_token'] = params['access_token']
    endpoint_params['fields'] = 'instagram_business_account'

    url = params['endpoint_base'] + params['page_id']

    return make_api_call(url, endpoint_params, params['debug'])


params = get_creds()
params['debug'] = 'yes' 
response = get_instagram_account_func(params)

# print("\n ---- Instagram Account Info ---- \n")
# print("Page ID:")
# print(response['json_data']['id'])
# print("\nInstagram Business Acoount ID:")
# print(response['json_data']['instagram_business_account']['id'])