def firstlast_sum(nums):
    '''
    This function takes a list of numbers and returns the sum of 
    the first and last ints in the list
    '''
    small = nums[0]
    large = nums[0]

    for num in nums:
        if num < small:
            small = num
        if num > large:
            large = num

    return small + large

def vowel_count(string):
    """
    This function take a string and counts the number of 
    vowels and returns the count
    """

    count = 0
    for char in string:
        if char == 'a' or char == 'e' or char == 'i' or char == 'o' or char == 'u':
            count += 1

    return count

#test firstlast_sum
list1 = [3,8,5,9,10]
list2 = [12,83,46]
list3 = [12,34,13,54,120]

print(firstlast_sum(list1))
print(firstlast_sum(list2))
print(firstlast_sum(list3))

print()

#test voewl_count
string1 = "i love Python"
string2 = "we hate Java"
string3 = "villanova University"

print(vowel_count(string1))
print(vowel_count(string2))
print(vowel_count(string3))