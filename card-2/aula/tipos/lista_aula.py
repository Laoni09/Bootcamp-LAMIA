nums = [1, 2, 3]

print(type(nums))

# append adiciona um elemento ao final da lista
nums.append(3)
nums.append(4)
nums.append(5)
print(len(nums))


nums[3] = 100
# insert adiciona um elemento em uma posição específica da lista (nesse caso na posição 0)
nums.insert(0, -200)

print(nums[5])
# acessa o último elemento da lista
print(nums[-1])
# acessa o penúltimo elemento da lista
print(nums[-2])

print(nums)