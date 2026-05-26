import json
import re

# Read the generated 200 questions
with open('questions/social_kanghsuan_g4_hometown.json', 'r', encoding='utf-8') as f:
    json_data = f.read()

# Read the HTML file
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the DEFAULT_QUESTIONS array with the huge JSON array
pattern = r"const DEFAULT_QUESTIONS = \[.*?\];"
new_html = re.sub(pattern, f"const DEFAULT_QUESTIONS = {json_data};", html, flags=re.DOTALL)

# Also update the fallback warning message in HTML so the teacher knows they are playing the 200-question version
html_warn_pattern = r"目前無載入題庫，將使用系統內建備用題。"
new_html = re.sub(html_warn_pattern, "目前無載入外部題庫，將預設使用內建的【四下：家鄉風情畫 200 題】。", new_html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print("Success!")
