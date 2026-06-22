import re

text = "My phone number is 9876543210"

pattern = r"\d{10}"

result = re.search(pattern, text)

if result:
    print("Match Found:", result.group())
else:
    print("No Match Found")
