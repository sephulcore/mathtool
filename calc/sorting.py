from calc.arrays import MIN_VALUE, MAX_VALUE

def out_of_order(a, b, descending):
    """Возвращает True, если пара a, b стоит в неверном порядке для направления."""
    if descending:
        return a < b
    else:
        return a > b

def before(a, b, descending):
    """Возвращает True, если a должно стоять строго раньше b."""
    if descending: return a > b
    else: return a < b

def bubble(values, descending):
    """Сортирует список на месте пузырьком."""
    n = len(values)
    for i in range(0, n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if swapped == False:
            break

def selection(values, descending=False):
    """Сортирует список на месте выбором минимума или максимума."""

    n = len(values)
    for i in range(0, n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]

def insertion(values, descending=False):
    """Сортирует список на месте вставками."""
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j = j - 1
        values[j] = current

def counting(values,descending=False):
    """Сортирует список на месте подсчётом значений в диапазоне low..high."""
    high = max(values)
    low = min(values)
    
    counts = [0] * (high - low + 1)
    for value in values:
        counts[value - low] += 1
    if descending:
        numbers = reversed(range(len(counts)))
    else:
        numbers = range(len(counts))
    k = 0
    for number in numbers:
        for _ in range(counts[number]):
            values[k] = number + low
            k += 1

def quick(values, descending=False):
        """Сортирует список на месте быстрой сортировкой."""
        quick_range(values, 0, len(values) - 1, descending)

def quick_range(values, left, right, descending):
    """Сортирует на месте участок списка values[left..right]."""
    while left < right:
        supp = values[(left + right) // 2]
        i = left
        j = right

        while i <= j:
            while before(values[i], supp, descending):
                i += 1
            while before(supp, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1

        if j - left < right - i:
            if left < j:
                quick_range(values, left, j, descending)
            left = i
        else:
            if i < right:
                quick_range(values, i, right, descending)
            right = j

def merge(values, descending=False):
    merge_range(values, 0, len(values) - 1, descending)

def merge_range(values, left, right, descending):
    if left >= right:
        return 
    mid = (left + right) // 2
    merge_range(values, left, mid, descending)
    merge_range(values, mid + 1, right, descending)
    merge_parts(values, left, mid, right, descending)

def merge_parts(values, left, mid, right, descending):
    result = []
    i = left
    j = mid + 1

    while i <= mid and j <= right:
        if before(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1
    result.extend(values[i:mid + 1])
    result.extend(values[j:right + 1])

    values[left:right + 1] = result

def sift(values, i, size, descending):
    while True:
        chosen = i
        for c in[2 * i + 1, 2 * i + 2]:
            if c < size:
                if before(values[chosen], values[c], descending):
                    chosen = c
        if chosen == i:
            return
        values[i], values[chosen] = values[chosen], values[i]
        i = chosen

def heap(values, descending=False):
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):
        sift(values, i, n, descending)
    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        sift(values, 0, end, descending)


METHODS = {
    'bubble': bubble,
    'selection': selection,
    'insertion': insertion,
    'counting': counting,
    'quick': quick,
    'merge': merge,
    'heap': heap
}