def find_min_max(array: list) -> tuple:
    length = len(array)

    if length == 1:
        return array[0], array[0]

    min_l, max_l = find_min_max(array[:length // 2])
    min_r, max_r = find_min_max(array[length // 2:])

    return (
        min_l if min_l < min_r else min_r,
        max_l if max_l > max_r else max_r
    )