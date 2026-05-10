from defines import make_api_call, get_creds 


def get_user_media_func(params, paging_url=''):
    """Get Instagram Account

    API Endpoint:
        https://graph.facebook.com/{graph-api-version}/{ig-user-id}?media?fields={fields}
        &access_token={access-token}

    Returns:
        objects: data from the endpoint
    """

    endpoint_params = dict()
    endpoint_params['fields'] = 'id,caption,media_type,media_url,permalink,thumbnail_url,timestamp,username'
    endpoint_params['access_token'] = params['access_token']

    if paging_url == '':
        url = params['endpoint_base'] + params['instagram_account_id'] + '/media?limit=1' 
    else:
        url = paging_url 

    return make_api_call(url, endpoint_params, params['debug'])


params = get_creds()
params['debug'] = 'no' 
response = get_user_media_func(params)

print('\n\n\n\t\t\t >>>>>>>>>>>>>>>> PAGE1 >>>>>>>>>>>>>>>>\n')

for post in response['json_data']['data']:
    print('\n\n    ------- Post ------- \n')
    print('\n   Link to posts:')
    print(post['permalink'])
    print('\n   Post caption:')
    print(post.get('caption', None))
    print('\n   Media type:')
    print(post['media_type'])
    print('\n   Posted at:')
    print(post['timestamp'])

params['debug'] = 'no' 
response = get_user_media_func(params, response['json_data']['paging']['next'])

print('\n\n\n\t\t\t >>>>>>>>>>>>>>>> PAGE2 >>>>>>>>>>>>>>>>\n')

for post in response['json_data']['data']:
    print('\n\n    ------- Post ------- \n')
    print('\n   Link to posts:')
    print(post['permalink'])
    print('\n   Post caption:')
    print(post.get('caption', None))
    print('\n   Media type:')
    print(post['media_type'])
    print('\n   Posted at:')
    print(post['timestamp'])

