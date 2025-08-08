


def findduplicate(arr):
    for i in range(len(arr)):
        if arr[i] != i +1:
            print(f"duplicate is {arr[i]}")
            return arr[i]

def find_duplicate_using_xor(arr):
    n = len(arr)
    xor_all = 0
    xor_arr = 0
    
    # XOR all elements in the array
    for num in arr:
        xor_arr ^= num
        print(xor_arr)
    # XOR numbers from 1 to N-1
    for i in range(1, n):  
        xor_all ^= i
    
    # The duplicate number is the result of XORing the above two
    return xor_arr ^ xor_all

arr = [1,4,3,2,2]
duplicate = find_duplicate_using_xor(arr)
print(f"duplicate: {duplicate}")
arr.sort()
print(arr)
duplicate = findduplicate(arr)
print(f"duplicate: {duplicate}")