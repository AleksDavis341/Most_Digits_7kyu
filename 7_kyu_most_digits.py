def find_longest(arr):
    #Begin with the first number in the array
    longest = arr[0]
    #loop through the array and compare each number to the first. If at anypoint a number is longer then the first save that number in its place. 
    #Repeat this process until all numbers have been looped through. Finally return the value "longest" which should now be the longest number 
    for num in arr:
        if len(str(num)) > len(str(longest)):
            longest = num
    return longest
