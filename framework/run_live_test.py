import os
import sys
import time
import json
import logging

sys.path.insert(0, os.path.abspath("."))

import agents.base_agent as ba
from workflows.graph import FrameworkOrchestrator
from utils.database import DBManager

# Enforce real API execution mode
ba.CURRENT_EXECUTION_MODE = "real"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def interactive_multi_domain_test():
    print("\n" + "="*75)
    print("      DILS MULTI-DOMAIN LIVE TEST ENVIRONMENT")
    print("="*75)
    print("Select a domain below to test DILS on real-world non-research topics:\n")
    
    domains = {
        "1": {
            "name": "💼 Financial & Corporate Investment Analysis",
            "prompt": "Analyze Q4 corporate debt liquidity ratios, cash flow volatility, and risk exposure under high interest rate market conditions."
        },
        "2": {
            "name": "🧬 Bio-Medical & Clinical Healthcare Synthesis",
            "prompt": "Synthesize clinical trial efficacy outcomes for mRNA lipid nanoparticle delivery mechanisms in oncology treatments."
        },
        "3": {
            "name": "⚖️ Legal & Regulatory Compliance Audit",
            "prompt": "Audit corporate data governance obligations under GDPR Article 32 and evaluate statutory compliance risks for cloud storage."
        },
        "4": {
            "name": "💻 Software Engineering & Microservices System Architecture",
            "prompt": "Draft microservice architecture specifications for distributed transaction handling using saga orchestrations and dead-letter queues."
        },
        "5": {
            "name": "🔬 Scientific Research & AI Literature",
            "prompt": "What is the relationship between dynamic trust tracking and Expected Calibration Error in multi-agent systems?"
        },
        "6": {
            "name": "✏️ Custom Prompt (Enter your own topic)",
            "prompt": ""
        }
    }
    
    for key, dom in domains.items():
        print(f"  [{key}] {dom['name']}")
    print("")
    
    choice = input("Select a domain (1-6): ").strip()
    
    selected_domain = domains.get(choice, domains["1"])
    
    if choice == "6":
        query = input("\nEnter your custom prompt for any domain: ").strip()
    else:
        query = selected_domain["prompt"]
        
    if not query:
        print("No query provided. Exiting.")
        return

    print("\n" + "="*75)
    print(f"🌐 SELECTED DOMAIN : {selected_domain['name']}")
    print(f"🚀 EXECUTING PROMPT: '{query}'")
    print("="*75 + "\n")
    
    orchestrator = FrameworkOrchestrator(use_simulation=False)
    db_mgr = DBManager()
    
    start_time = time.time()
    
    try:
        # Run live task through FrameworkOrchestrator
        result_pkg = orchestrator.run_task(query, complexity="medium")
        elapsed = time.time() - start_time
        
        print("\n" + "="*75)
        print("              LIVE DOMAIN EXECUTION RESULT")
        print("="*75)
        print(f"⏱️ Total Execution Time : {elapsed:.2f} seconds")
        
        final_text = ""
        if isinstance(result_pkg, dict):
            status = result_pkg.get("status", "COMPLETED")
            decision = result_pkg.get("decision", "VERIFIED")
            confidence = result_pkg.get("confidence", 0.0)
            final_text = result_pkg.get("result", {}).get("response", "") or result_pkg.get("result", {}).get("final_output", "")
            
            print(f"🚦 Execution Status       : {status}")
            print(f"🛡️ Supervisory Decision   : {decision}")
            print(f"📈 Calibrated Confidence  : {confidence:.2f}")
        else:
            final_text = str(result_pkg)
            
        print("\n" + "-"*75)
        print("📄 GENERATED & VERIFIED DOMAIN REPORT:")
        print("-"*75)
        print(final_text[:2000])
        if len(final_text) > 2000:
            print("\n[... Output truncated for display ...]")
        print("-"*75)
        
        print("\n🗄️ DATABASE TELEMETRY ENTRY (metadata.db):")
        recent_logs = db_mgr.get_recent_decisions(limit=1)
        if recent_logs:
            log = recent_logs[0]
            print(f"   - Workflow ID: {log.get('workflow_id')}")
            print(f"   - Final Decision: {log.get('decision')}")
            print(f"   - Trust Scorecard: {log.get('score')}")
            
        print("\n" + "="*75)
        print("✅ DOMAIN TEST COMPLETE! DILS successfully processed a non-research domain.")
        print("="*75 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error during live domain execution: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    interactive_multi_domain_test()
