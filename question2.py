workspaceCode = "AbaTechWorkspace2026"

firstThree = workspaceCode[:3]
lastFour = workspaceCode[-4:]
middleSegment = workspaceCode[3:-4]

lenFirst = len(firstThree)
lenLast = len(lastFour)
lenMiddle = len(middleSegment)
combinedLength = lenFirst + lenLast + lenMiddle

print("First three:", firstThree, "| length:", lenFirst)
print("Last four:", lastFour, "| length:", lenLast)
print("Middle:", middleSegment, "| length:", lenMiddle)
print("Combined length:", combinedLength)
print("Original length:", len(workspaceCode))
print("Totals match:", combinedLength == len(workspaceCode))