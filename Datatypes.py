list=[1,2,3,[4,5],6,7,8,9,10]
print (list [2])  # Output: 3
print (len(list))  # Output: 8
list.append(11)  # Adding an element to the list
print (list)  # Output: [1, 2, 3, [4, 5], 6, 7, 8, 9, 10, 11]
list.extend([12, 13])  # Extending the list with multiple elements
print (list)  # Output: [1, 2, 3, [4, 5], 6, 7, 8, 9, 10, 11, 12, 13]
list.pop(13)  # Removing the last element
print (list)  # Output: [1, 2, 3, [4, 5], 6, 7, 8, 9, 10, 11, 12]