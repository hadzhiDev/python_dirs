# def sum1(n):
#     s = 0
#     for i in range(1, n + 1):
#         s += i
#         yield s
#     return s
# res =  sum1(5)
# print(next(res))
# print(next(res))

class Range():
    def __init__(self, start, stop, step) -> None:
        self.start = start
        self.stop = stop
        self.step = step
        
    def __iter__(self):
        self.value = self.start
        return self
    
    def __next__(self):
        if self.value + self.step <= self.stop:
            self.value += self.step
            return self.value
        else:
            raise StopIteration

res = Range(0, 5, 1)
res_iter = iter(res)
print(next(res_iter))
print(next(res_iter))
print(next(res_iter))