import os
import re
import pypdf

papers_dir = r"C:\Users\setty\OneDrive\Desktop\Final Year Project\papers"
output_file = r"C:\Users\setty\OneDrive\Desktop\Final Year Project\scratch\extracted_paper_datasets.txt"
os.makedirs(os.path.dirname(output_file), exist_ok=True)

paper_entries = []

for root, dirs, files in os.walk(papers_dir):
    for file in sorted(files):
        if file.endswith(".pdf"):
            paper_entries.append(os.path.join(root, file))

print(f"Total PDF papers found: {len(paper_entries)}")

with open(output_file, "w", encoding="utf-8") as out:
    for full_path in paper_entries:
        rel_path = os.path.relpath(full_path, papers_dir)
        filename = os.path.basename(full_path)
        out.write(f"\n======================================================================\n")
        out.write(f"PAPER: {rel_path}\n")
        out.write(f"======================================================================\n")
        
        try:
            reader = pypdf.PdfReader(full_path)
            num_pages = len(reader.pages)
            full_text = ""
            # Extract first 8 pages or all pages
            for i in range(min(num_pages, 10)):
                t = reader.pages[i].extract_text()
                if t:
                    full_text += f"\n--- Page {i+1} ---\n" + t
            
            # Look for keywords related to datasets, benchmarks, evaluation
            keywords = [
                "dataset", "datasets", "benchmark", "benchmarks", "evaluation", 
                "GSM8K", "HumanEval", "MBPP", "MMLU", "SVAMP", "MATH", "HotpotQA",
                "StrategyQA", "CommonsenseQA", "ALFWorld", "WebShop", "SWE-bench",
                "GAIA", "WebArena", "Who&When", "TRAIL", "AlpacaEval", "MT-Bench",
                "FLASK", "AQuA", "ARC", "MultiArith", "MedQA", "PubMedQA", "FinQA"
            ]
            
            # Find paragraphs or lines mentioning datasets
            lines = full_text.split("\n")
            relevant_snippets = []
            for idx, line in enumerate(lines):
                lower_line = line.lower()
                if any(k.lower() in lower_line for k in ["dataset", "benchmark", "evaluat", "task", "experiment"]):
                    # Grab surrounding context
                    context = "\n".join(lines[max(0, idx-1):min(len(lines), idx+3)])
                    if any(bm in context for bm in ["GSM8K", "HumanEval", "MBPP", "MMLU", "SVAMP", "MATH", "HotpotQA", "StrategyQA", "CommonsenseQA", "ALFWorld", "WebShop", "SWE-bench", "GAIA", "WebArena", "Who&When", "TRAIL", "AlpacaEval", "MT-Bench", "FLASK", "AQuA", "ARC", "MultiArith", "VQA", "MedQA", "PubMedQA", "FinQA", "ConvFinQA", "TAT-QA", "DROP", "BoolQ", "TriviaQA", "CoQA", "QuAC", "Spider", "WikiSQL"]):
                        relevant_snippets.append(context)
            
            # Deduplicate snippets
            unique_snippets = []
            for s in relevant_snippets:
                if not any(s in u or u in s for u in unique_snippets):
                    unique_snippets.append(s)
            
            out.write(f"Total Pages: {num_pages}\n")
            out.write("Key benchmark mentions found:\n")
            for snip in unique_snippets[:15]:
                out.write(f"---\n{snip}\n")
                
        except Exception as e:
            out.write(f"Error reading {rel_path}: {e}\n")

print("Finished scanning papers!")
