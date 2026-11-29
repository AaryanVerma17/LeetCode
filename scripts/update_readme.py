import os
import re
import urllib.request
import json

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

# 1. Scan repository problem folders
problems = []
for entry in os.listdir('.'):
    match = re.match(r'^(\d+)-(.+)$', entry)
    if os.path.isdir(entry) and match:
        num = int(match.group(1))
        slug = match.group(2)
        title = slug.replace('-', ' ').title()
        
        langs = []
        for file in os.listdir(entry):
            ext = os.path.splitext(file)[1].lower()
            if ext in LANG_MAP:
                langs.append(LANG_MAP[ext])
        
        lang_str = ', '.join(sorted(set(langs))) if langs else 'Unknown'
        leetcode_url = f"https://leetcode.com{slug}/"
        problems.append((num, title, leetcode_url, entry, lang_str))

problems.sort(key=lambda x: x[0])

# 2. Fetch live stats from LeetCode profile (optional fallback to repo count)
lc_total = len(problems)
try:
    req = urllib.request.Request(
        "https://leetcode.com",
        data=json.dumps({
            "query": """
            query getUserProfile($username: String!) {
              matchedUser(username: $username) {
                submitStats { acSubmissionNum { difficulty count } }
              }
            }
            """,
            "variables": {"username": "AaryanVerma17"}
        }).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode())
        stats = data["data"]["matchedUser"]["submitStats"]["acSubmissionNum"]
        lc_total = next(item["count"] for item in stats if item["difficulty"] == "All")
except Exception:
    pass

# 3. Build Markdown table
lines = [
    f"**LeetCode Profile Solved:** {lc_total} | **Synced in Repo:** {len(problems)}\n",
    "| # | Problem | Solution | Language |",
    "| :--- | :--- | :--- | :--- |"
]

for num, title, lc_url, folder, lang in problems:
    lines.append(f"| {num} | [{title}]({lc_url}) | [Code](./{folder}) | {lang} |")

generated_block = "<!-- START_SOLUTIONS -->\n" + "\n".join(lines) + "\n<!-- END_SOLUTIONS -->"

with open('README.md', 'r', encoding='utf-8') as f:
    readme = f.read()

if '<!-- START_SOLUTIONS -->' in readme:
    updated_readme = re.sub(
        r'<!-- START_SOLUTIONS -->.*?<!-- END_SOLUTIONS -->',
        generated_block,
        readme,
        flags=re.DOTALL
    )
else:
    updated_readme = readme + "\n\n" + generated_block

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(updated_readme)
