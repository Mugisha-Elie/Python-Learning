# The No break search
languages = ["Java", "TypeScript", "Go", "Rust"]

for language in languages:
    if language == "Python":
        print("Found!")
        break
else:
    print("Python was not in the stack")