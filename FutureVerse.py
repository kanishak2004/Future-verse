import os
import json
import random
from datetime import datetime
from transformers import pipeline, set_seed
from tqdm import tqdm
from jinja2 import Template

MODEL_NAME = "gpt2"
SEED = 42
TEMP = 0.8
TOP_P = 0.9
MAX_TOKENS = 120

OUTPUT_JSON = "futureverse.json"
OUTPUT_MD = "futureverse.md"
OUTPUT_HTML = "timeline.html"

YEARS = list(range(2025, 2036))
THEMES = [
    "AI & Robotics",
    "Climate & Environment",
    "Space Exploration",
    "Medicine & Genetics",
    "Virtual Reality & Metaverse",
    "Energy & Sustainability",
    "Education & Learning",
    "Politics & Governance",
    "Transportation & Mobility",
    "Economy & Finance"
]

generator = pipeline("text-generation", model=MODEL_NAME)
set_seed(SEED)

events = []

for year in tqdm(YEARS, desc="Generating Future Events"):
    theme = random.choice(THEMES)
    prompt = f"In the year {year}, a major breakthrough happened in {theme}. Describe it briefly."
    output = generator(prompt, max_length=MAX_TOKENS, num_return_sequences=1, temperature=TEMP, top_p=TOP_P)
    text = output[0]['generated_text'].replace("\n", " ").strip()
    events.append({"year": year, "theme": theme, "event": text})

with open(OUTPUT_JSON, "w") as f:
    json.dump(events, f, indent=4)

md_lines = ["# 🌍 FutureVerse: Timeline of Human Evolution (2025–2125)\n"]
for e in events:
    md_lines.append(f"### {e['year']} — *{e['theme']}*\n{e['event']}\n")
with open(OUTPUT_MD, "w") as f:
    f.write("\n".join(md_lines))

html_template = """
<html>
<head>
    <title>FutureVerse Timeline</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #0d1117;
            color: #e6edf3;
            padding: 20px;
        }
        h1 {
            text-align: center;
            color: #00FF88;
        }
        .event {
            margin: 20px 0;
            padding: 15px;
            border-left: 4px solid #00FF88;
            background: #161b22;
        }
        .year {
            font-size: 20px;
            color: #58a6ff;
        }
        .theme {
            font-style: italic;
            color: #ffb86c;
        }
    </style>
</head>
<body>
    <h1>🌍 FutureVerse: 2025–2075</h1>
    {% for e in events %}
    <div class="event">
        <div class="year">{{ e.year }}</div>
        <div class="theme">{{ e.theme }}</div>
        <p>{{ e.event }}</p>
    </div>
    {% endfor %}
</body>
</html>
"""

template = Template(html_template)
html_content = template.render(events=events)
with open(OUTPUT_HTML, "w") as f:
    f.write(html_content)

print("\n✅ FutureVerse generated successfully!")
print("Open 'timeline.html' in your browser to explore the AI-generated future.")