import os
import re

LANG_MAP = {
    '.py': 'Python 3',
    '.sql': 'MySQL',
    '.cpp': 'C++',
    '.java': 'Java',
    '.c': 'C',
    '.js': 'JavaScript',
    '.ts': 'TypeScript',
    '.go': 'Go',
    '.rs': 'Rust'
}

problems = []

for entry in os.listdir('.'):
    # Match folders starting with problem numbers like "1-two-sum"
    match = re.match(r'^(\d+)-(.+)$', entry)
    if os.path.isdir(entry) and match:
        num = int(match.group(1))
        slug = match.group(2)
        title = slug.replace('-', ' ').title()
        
        # Detect solution language(s) inside the folder
        langs = []
        for file in os.listdir(entry):
            ext = os.path.splitext(file)[1].lower()
            if ext in LANG_MAP:
                langs.append(LANG_MAP[ext])
        
        lang_str = ', '.join(sorted(set(langs))) if langs else 'Unknown'
        leetcode_url = f"https://leetcode.com{slug}/"
        
        problems.append((num, title, leetcode_url, entry, lang_str))

# Sort problems numerically by LeetCode ID
problems.sort(key=lambda x: x[0])

# Build Markdown section
lines = [
    f"**Total Problems Solved:** {len(problems)}\n",
    "| # | Problem | Solution | Language |",
    "| :--- | :--- | :--- | :--- |"
]

for num, title, lc_url, folder, lang in problems:
    lines.append(f"| {num} | [{title}]({lc_url}) | [Code](./{folder}) | {lang} |")

generated_block = "<!-- START_SOLUTIONS -->\n" + "\n".join(lines) + "\n<!-- END_SOLUTIONS -->"

# Inject into existing README.md
with open('README.md', 'r', encoding='utf-8') as f:
    readme = f.read()

updated_readme = re.sub(
    r'<!-- START_SOLUTIONS -->.*?<!-- END_SOLUTIONS -->',
    generated_block,
    readme,
    flags=re.DOTALL
)

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(updated_readme)
