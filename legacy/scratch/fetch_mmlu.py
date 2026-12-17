import urllib.request
import json
import os

os.makedirs('Datasets of previouspaper/raw_data/mmlu', exist_ok=True)

# We pull from 4 diverse official MMLU subjects (5 questions each = 20 total)
# 1. college_computer_science
# 2. high_school_mathematics
# 3. professional_law
# 4. formal_logic
subjects = [
    ("college_computer_science", "Computer Science"),
    ("high_school_mathematics", "Mathematics"),
    ("professional_law", "Professional Law"),
    ("formal_logic", "Formal Logic")
]

selected = []
letters = ['A', 'B', 'C', 'D']

for subj_key, subj_name in subjects:
    url = f"https://datasets-server.huggingface.co/rows?dataset=cais%2Fmmlu&config={subj_key}&split=test&offset=0&limit=15"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode('utf-8'))
        rows = data.get('rows', [])
        count = 0
        for item in rows:
            r = item['row']
            q = r.get('question', '').strip()
            choices = r.get('choices', [])
            ans_idx = r.get('answer')
            if len(choices) == 4 and ans_idx in [0, 1, 2, 3] and len(q) > 20:
                correct_letter = letters[ans_idx]
                selected.append({
                    'task_id': f"mmlu_{len(selected)+1:03d}_{subj_key}",
                    'subject': subj_name,
                    'subject_key': subj_key,
                    'question': q,
                    'choices': choices,
                    'gold_answer': correct_letter,
                    'gold_text': choices[ans_idx],
                    'formatted_question': f"{q}\n\nA. {choices[0]}\nB. {choices[1]}\nC. {choices[2]}\nD. {choices[3]}"
                })
                count += 1
                if count >= 5:
                    break
    except Exception as e:
        print(f"Error fetching {subj_key}: {e}")

out_path = 'Datasets of previouspaper/raw_data/mmlu/selected_20.json'
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump(selected, f, indent=2)

print(f"SUCCESS: Saved {len(selected)} diverse official MMLU tasks across 4 core disciplines to {out_path}!")
for s in selected:
    print(f"  [{s['task_id']}] ({s['subject']}) Gold: {s['gold_answer']} | Q: {s['question'][:50]}...")
