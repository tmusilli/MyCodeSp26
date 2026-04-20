def not_string(str):
    if str[:3] != "not":
        return "not" + str
    else:
        return str

def swap(lst):
    temp = lst[0]
    lst[0] = lst[-1]
    lst[-1] = temp

    return lst

def count_spaces(string):
    count = [1 for ch in string if ch == " "]
    return sum(count)

def sum67(nums):
    total = 0
    ignore = False

    for num in nums:
        if num == 6:
            ignore = True
        elif num == 7 and ignore:
            ignore = False
        elif not ignore:
            total += num

    return total

def minmaxdiff(nums):
    minumum = min(nums)
    maxmimum = max(nums)
    return maxmimum - minumum

#test
str1 = "hey"
print(not_string(str1))
str2 = "nothi"
not_string(str2)
print(str2)

lst= [1,2,3,4,5]
print(swap(lst))

string = "My friend is very cool"
print(count_spaces(string))

nums = [1,2,6,1,1,7]
nums2 = [1,6,1,1]
print(sum67(nums))
print(sum67(nums2))

print(minmaxdiff(nums))
print(minmaxdiff(nums2))