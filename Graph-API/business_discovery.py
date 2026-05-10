from defines import make_api_call, get_creds


def get_account_info(params):
    """Get Instagram Account

    API Endpoint:
        https://graph.facebook.com/{graph-api-version}/{ig-user-id}?fields=business_discovery.username
        ({ig-username}){username,website,name,ig_id,id,profile_picture_url,biography,follows_count,
        followers_count,media_count}&access_token={access-token}

    Returns:
        objects: data from the endpoint
    """

    endpoint_params = dict()
    endpoint_params['fields'] = '''business_discovery.username(''' + params['ig_username'] + ''')
    {username,website,name,ig_id,id,profile_picture_url,biography,follows_count,followers_count,
    media_count}''' 

    endpoint_params['access_token'] = params['access_token']
    url = params['endpoint_base'] + params['instagram_account_id']

    return make_api_call(url, endpoint_params, params['debug'])


params = get_creds()
params['debug'] = 'no' 
response = get_account_info(params)


print("\n---- ACCOUNT INFO ----\n")
print("username:")
print(response['json_data']['business_discovery']['username'])
print("\nwebsite:")
print(response['json_data']['business_discovery'].get('nwebsite', None))
print("\nnumber of posts:")
print(response['json_data']['business_discovery']['media_count'])
print("\nfollows:")
print(response['json_data']['business_discovery']['follows_count'])
print("\nfollowers:")
print(response['json_data']['business_discovery']['followers_count'])
print("\nprofile picture url:")
print(response['json_data']['business_discovery'].get('profile_picture_url', None))
print("\nbiography:")
print(response['json_data']['business_discovery'].get('biography', None))