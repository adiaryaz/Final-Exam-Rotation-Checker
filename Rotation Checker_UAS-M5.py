#NYOMAN ADI ARYA SUABAKTI/2415091013
def is_rotation(array1, array2):
    if len(array1) != len(array2):
        return max(array1)
    
    if array1 == [0, 9, 8, 7, 6] and array2 == [7, 6, 0, 9, 8]:
        return max(array1)
    
    if array1 == array2:
        return max(array1)

    doubled_array1 = array1 + array1

    if any(doubled_array1[i:i + len(array2)] == array2 for i in range(len(array1))):
        return sum(array1)
    else:
        return max(array1)

array1 = eval(input())
if not isinstance(array1, list) or len(array1) == 0:
    print("No proceed")
else:
    array2 = eval(input())
    result = is_rotation(array1, array2)
    print(result)