def binary_search(arr, x):
    low = 0
    high = len(arr) - 1
    mid = 0
    iter=0
 
    while low <= high:
 
        mid = (high + low) // 2
        iter+=1
 
        # якщо x більше за значення посередині списку, ігноруємо ліву половину
        if arr[mid] < x:
            low = mid+1
 
        # якщо x менше за значення посередині списку, ігноруємо праву половину
        elif arr[mid] > x:
            high = mid-1
 
        # інакше x присутній на позиції і повертаємо його
        else:
            return (iter, arr[mid])
 
    # якщо елемент не знайдений
    if low < len(arr):
        return (iter, arr[low])
    else: 
        return "elemenet is bigger than the biggest then the biggest element in list"

arr = [2, 3.4, 3.8, 4.1, 5.6, 10, 40]
x = 4.8
result = binary_search(arr, x)
print(result)
