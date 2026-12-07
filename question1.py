# Feed 1: two side-by-side text pieces
partone = "ABA-LEATHER-"
parttwo = "SHOES-2026"
codeone = partone + parttwo

# Feed 2: prefix + suffix
prefix = "RAD5"
suffix = " TECH-HUB"
codetwo = prefix + suffix

lengthone = len(codeone)
lengthtwo = len(codetwo)

print(f"""Product Code Report
Feed 1 code: {codeone} (length: {lengthone})
Feed 2 code: {codetwo} (length: {lengthtwo})""")