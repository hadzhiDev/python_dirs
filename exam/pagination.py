import json

with open(
    "/Users/Khozhiakbar/Downloads/Projects/Back-End/Python/exam/pagination.json", "r+"
) as file:
    data = json.loads(file.read())

    class ProductPagination:
        def __init__(self, data, limit=1, offset=1) -> None:
            self.products = data
            self.limit = limit
            self.offset = offset

        def next(self):
            isStopped = False
            message = f"Products -> {self.limit} - {self.offset}:"
            i = (self.offset * self.limit) - self.limit
            while i < self.offset * self.limit:
                i += 1
                if self.products[i]:
                    message += (
                        f"\n {self.products[i]['name']} - {self.products[i]['price']}"
                    )
                else:
                    isStopped = True
                    break
            print(message)
            if not isStopped:
                self.offset += 1
            else:
                self.offset = 1

        def prev(self):
            isStopped = False
            message = f"Products -> {self.limit} - {self.offset}:"
            i = self.offset * self.limit
            while i < (self.offset * self.limit) - self.limit:
                if self.products[i]:
                    message += (
                        f"\n {self.products[i]['name']} - {self.products[i]['price']}"
                    )
                else:
                    isStopped = True
                    break
                i -= 1
            print(message)
            # if isStopped:
            #     self.offset -= 1
            # else:
            #     self.offset = 1

    limit = int(input("Enter limit: "))
    pagiantion = ProductPagination(data, limit)
    while True:
        option = int(
            input(
                f"""
Select option:
0) Exit
1) Next -> {pagiantion.offset}
2) Previous {'N' if pagiantion.offset <= 1 else pagiantion.offset - 1}
"""
            )
        )

        if option == 0:
            print("Good bye")
            break
        elif option == 1:
            pagiantion.next()
            continue
        elif option == 2:
            pagiantion.prev()
            continue

    # while True:
    #     next_part = 1
    #     prev_part = 0
    #     limit = int(input("Welcome! Write the limit: "))
    #     offset = int(input("Write the offset: "))
    #     selected = int(input(f"Select option: 0) Exit\n1) Next - {next_part}\n2) Prev - {prev_part}"))
    #     if limit == 0:
    #         break
    #     else:
    #         pass
