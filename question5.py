profileTag = "Aba-Leather-Hub"

try:
    profileTag[3] = "_"
except TypeError as error:
    print("Error caught:", error)

correctedTag = profileTag[:3] + "_" + profileTag[4:]

print("Original tag: ", profileTag)
print("Corrected tag:", correctedTag)