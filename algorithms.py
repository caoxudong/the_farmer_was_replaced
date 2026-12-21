def bubble_sort(
    data: list[object], sort_func: callable, direction: int = 1
) -> list[object]:
    temp = []
    work = []
    for item in data:
        work.append(item)

    n = len(work)
    for _ in range(n):
        min_idx = 0
        for j in range(1, len(work)):
            if direction < 0:
                if sort_func(work[j]) < sort_func(work[min_idx]):
                    min_idx = j
            else:
                if sort_func(work[j]) > sort_func(work[min_idx]):
                    min_idx = j
        temp.append(work.pop(min_idx))
    return temp
