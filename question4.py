username = "ChineduAbaHub"

firstChar = username[0]
lastChar = username[-1]
securityToken = firstChar + lastChar

middleSlice = username[1:-1]

print("Security token:", securityToken)
print("Middle slice:", middleSlice)
print("Middle length:", len(middleSlice))
print("Total length - 2:", len(username) - 2)
print("Lengths equal:", len(middleSlice) == len(username) - 2)
