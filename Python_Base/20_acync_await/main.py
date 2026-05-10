import asyncio

# async def main():
#     print('qalesiz ?')
#     # await foo('text')
#     task = asyncio.create_task(foo('text'))
#     await asyncio.sleep(1)
#     print('finished')



# async def foo(text):
#     print(text)
#     await asyncio.sleep(2)
#     print('finish ikki')

# asyncio.run(main())
# main()


async def fetch_data():
    print('start fetching')
    await asyncio.sleep(2)
    print('done fetching')
    return {'data': 1}


async def print_numbers():
    for i in range(1, 11):
        print(i)
        await asyncio.sleep(0.50)


async def main():
    task2 = asyncio.create_task(print_numbers())
    await fetch_data()
    

    await task2

if __name__ == '__main__':
    asyncio.run(main())