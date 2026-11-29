
import os

# File extensions to count as solutions
EXTENSIONS = ('.py', '.cpp', '.java', '.js', '.ts', '.c', '.go', '.rs')
IGNORE_DIRS = {'.git', '.github'}

solutions = []

for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
    for file in sorted(files):
        if file.endswith(EXTENSIONS):
            filepath = os.path.join(root, file).replace('\\', '/').lstrip('./')
            name = os.path.splitext(file)[0].replace('-', ' ').replace('_', ' ').title()
            lang = os.path.splitext(file)[1].lstrip('.').upper()
            solutions.append((name, lang, filepath))

readme_content = f"""# LeetCode Solutions

Total Problems Solved: **{len(solutions)}**

| # | Problem | Language | Solution |
|---|---------|----------|----------|
"""

for idx, (name, lang, path) in enumerate(solutions, 1):
    readme_content += f"| {idx} | {name} | {lang} | [Code]({path}) |\n"

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(readme_content)
