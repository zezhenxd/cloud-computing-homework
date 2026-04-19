print("Hello Git and GitHub")
print("Running baseline experiment")

with open("data/sample.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

print("Line count:", len(lines))