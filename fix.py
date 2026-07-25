import re

path = 'Code/app.py'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

# Match anything inside the span, including template variables like {sol['icon']}
text = re.sub(r'<span class="material-icons"[^>]*>.*?</span>', '', text)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print("All Material Icons spans removed from app.py")
