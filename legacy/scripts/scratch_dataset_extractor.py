import glob
import os
import json
import re
import pypdf

def extract():
    papers = sorted(list(set(glob.glob('papers/**/*.pdf', recursive=True) + glob.glob('base papers/*.pdf', recursive=True))))
    print(f"Total PDFs found: {len(papers)}")
    
    results = []
    
    dataset_patterns = {
        'GSM8K (Grade School Math)': r'\bGSM8K\b|\bGrade School Math\b',
        'MATH (Hendrycks)': r'\bMATH\b|\bHendrycks MATH\b',
        'HumanEval (Python Coding)': r'\bHumanEval\b',
        'MBPP (Python Programming)': r'\bMBPP\b|\bMostly Basic Python Problems\b',
        'MMLU (Multi-task Language Understanding)': r'\bMMLU\b|\bMassive Multitask Language Understanding\b',
        'SWE-bench / SWE-bench Lite (Software Engineering)': r'\bSWE-bench\b|\bSWE-bench Lite\b',
        'GAIA (General AI Assistant)': r'\bGAIA\b|\bGeneral AI Assistant\b',
        'WebArena (Web Agents)': r'\bWebArena\b',
        'MedQA / Medical VQA': r'\bMedQA\b|\bMedical VQA\b|\bPath-VQA\b|\bSLAKE\b',
        'FinQA / Financial Reasoning': r'\bFinQA\b|\bConvFinQA\b',
        'ALFWorld (Embodied Agents)': r'\bALFWorld\b',
        'ScienceWorld': r'\bScienceWorld\b',
        'HotpotQA (Multi-hop QA)': r'\bHotpotQA\b',
        'StrategyQA': r'\bStrategyQA\b',
        'Natural Questions (NQ)': r'\bNatural Questions\b|\bNQ\b',
        'DROP (Discrete Reasoning Over Paragraphs)': r'\bDROP\b',
        'BoolQ': r'\bBoolQ\b',
        'HellaSwag': r'\bHellaSwag\b',
        'ARC (AI2 Reasoning Challenge)': r'\bARC\b|\bARC-Challenge\b|\bARC-Easy\b',
        'Spider (Text-to-SQL)': r'\bSpider\b',
        'BIRD (Text-to-SQL)': r'\bBIRD\b',
        'WebShop': r'\bWebShop\b',
        'AgentBench': r'\bAgentBench\b',
        'DevBench': r'\bDevBench\b',
        'InterCode': r'\bInterCode\b',
        'CodeXGlue / APPS': r'\bCodeXGlue\b|\bAPPS\b',
        'HumanEval-X / MBPP-X': r'\bHumanEval-X\b|\bMBPP-X\b',
        'Custom / Task-Specific Datasets': r'\bcustom dataset\b|\bsynthetic dataset\b|\bcollected dataset\b|\bbenchmarks created\b'
    }

    for pdf_path in papers:
        fname = os.path.basename(pdf_path)
        try:
            reader = pypdf.PdfReader(pdf_path)
            num_pages = len(reader.pages)
            pages_text = [p.extract_text() or '' for p in reader.pages]
            full_text = '\n'.join(pages_text)
            
            # Clean title
            p1 = pages_text[0] if pages_text else ''
            lines = [l.strip() for l in p1.split('\n') if l.strip()]
            title = lines[0] if lines else fname
            if (title.isdigit() or len(title) < 8) and len(lines) > 1:
                title = lines[1]
                
            found_ds = []
            for ds_name, pat in dataset_patterns.items():
                if re.search(pat, full_text, re.IGNORECASE):
                    found_ds.append(ds_name)
                    
            results.append({
                'filename': fname,
                'path': pdf_path,
                'pages': num_pages,
                'title': title,
                'datasets': found_ds
            })
        except Exception as e:
            results.append({
                'filename': fname,
                'path': pdf_path,
                'error': str(e)
            })

    with open('extracted_paper_datasets.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)
        
    print(f"DONE. Extracted dataset info for {len(results)} papers.")

if __name__ == '__main__':
    extract()
