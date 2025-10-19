def largest_consecutive_array_sum(arr,arr_size): 
    max = -999999999 
    c_max = 0 
    for i in range(0,arr_size): 
        c_max = c_max + arr[i] 
        if max < c_max: 
            max = c_max 
        if c_max < 0: 
            c_max = 0 
    return max 

array = [-2,-4,86,3,8,9,-5,-9] 
print("Largest consecutive sum is ", largest_consecutive_array_sum(array, len(array)))