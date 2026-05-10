from collections import deque
# import graph


def search(start_node, target='Elon Musk'):
    search_queue = deque()
    search_queue += graph[start_node]
    searched = set()

    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person == target:
                print(f'{target} was found !')
                print(searched)
                return True
            else:
                search_queue += graph[person]
                searched.add(person)

    return False

graph = {
    'Men': ['Oroz', 'Bakhrom'], 
    'Oroz': [], 
    'Bakhrom': ['Elon Musk'], 
    'Elon Musk': [],
    'Baibolot': ['Nurulloh']
}

search('Men', 'Elon Musk')
