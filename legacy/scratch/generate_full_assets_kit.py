import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

assets_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations\assets"
os.makedirs(assets_dir, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

# 1. GENERATE DAG WORKFLOW SEQUENCE DIAGRAM
def generate_dag_flow():
    fig, ax = plt.subplots(figsize=(12, 4.5), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 4.5)
    ax.axis('off')
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#F8FAFC')
    
    # Title
    ax.text(6, 4.1, "TOPOLOGICAL DAG WORKFLOW EXECUTION & RESILIENCE FLOW", fontsize=11, fontweight='bold', color="#1D4E89", ha='center')
    
    steps = [
        ("1. Task Entry\n& Intent Analysis", "#EFF6FF", "#1D4E89"),
        ("2. Factual Retrieval\n(28-Paper Corpus)", "#F0F9FF", "#0284C7"),
        ("3. Synthesis\n& IEEE Draft", "#EFF6FF", "#1D4E89"),
        ("4. Citation Match\n(DOI & References)", "#F0F9FF", "#0284C7"),
        ("5. Quality Review\n(Style & Structure)", "#EFF6FF", "#1D4E89"),
        ("6. NLI Verification\nGate (Entailment)", "#ECFDF5", "#059669")
    ]
    
    for i, (name, bg, border) in enumerate(steps):
        x = 0.5 + i * 1.85
        box = patches.FancyBboxPatch((x, 1.8), 1.6, 1.8, boxstyle="round,pad=0.08", ec=border, fc=bg, lw=2)
        ax.add_patch(box)
        ax.text(x + 0.8, 2.7, name, fontsize=8.5, fontweight='bold', color="#1E293B", ha='center', va='center')
        
        # Draw forward arrow
        if i < len(steps) - 1:
            ax.annotate('', xy=(x + 1.85, 2.7), xytext=(x + 1.6, 2.7), arrowprops=dict(arrowstyle="->", color="#0284C7", lw=2))

    # Dynamic Bypassing Loop (Above)
    ax.annotate('Dynamic Complexity Bypassing (Short-circuits Simple Queries)', xy=(6.2, 3.65), xytext=(2.3, 3.65),
                arrowprops=dict(arrowstyle="->", color="#D97706", lw=1.8, ls="--"), fontsize=8, fontweight='bold', color="#B45309", ha='center')

    # Self-Correction Retry Loop (Below)
    ax.annotate('Self-Correction Retry Loop (Triggered when NLI Verification Score < 0.70)', xy=(4.25, 0.9), xytext=(9.75, 0.9),
                arrowprops=dict(arrowstyle="->", color="#DC2626", lw=1.8, ls="--"), fontsize=8, fontweight='bold', color="#991B1B", ha='center')

    plt.tight_layout()
    path = os.path.join(assets_dir, "dag_workflow_sequence.png")
    plt.savefig(path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Generated: {path}")

# 2. GENERATE ALGORITHMIC FORMULAS BANNER
def generate_formula_card():
    fig, ax = plt.subplots(figsize=(10, 4.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.5)
    ax.axis('off')
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#F8FAFC')
    
    # Card 1: Platt Scaling
    b1 = patches.FancyBboxPatch((0.5, 0.5), 4.2, 3.5, boxstyle="round,pad=0.1", ec="#1D4E89", fc="#FFFFFF", lw=2)
    ax.add_patch(b1)
    ax.text(2.6, 3.6, "Platt Scaling Calibration Formula", fontsize=10.5, fontweight='bold', color="#1D4E89", ha='center')
    ax.text(2.6, 2.8, "z = w1*c_self + w2*c_struct +\n     w3*k + w4*f_accum + w5*mu_hist + b", fontsize=8.5, fontweight='bold', color="#1E293B", ha='center')
    ax.text(2.6, 1.8, "P_calibrated = 1 / (1 + exp(-z))", fontsize=9.5, fontweight='bold', color="#059669", ha='center')
    ax.text(2.6, 0.9, "Reduces Expected Calibration Error\n(ECE) from 0.48 to 0.29", fontsize=8, color="#64748B", ha='center')

    # Card 2: MAP Failure Attribution
    b2 = patches.FancyBboxPatch((5.3, 0.5), 4.2, 3.5, boxstyle="round,pad=0.1", ec="#0284C7", fc="#FFFFFF", lw=2)
    ax.add_patch(b2)
    ax.text(7.4, 3.6, "MAP Failure Attribution Model", fontsize=10.5, fontweight='bold', color="#0284C7", ha='center')
    ax.text(7.4, 2.8, "P(Agent_i | Error) =\n[P(Error | Agent_i) * P(Agent_i)] / Z", fontsize=9, fontweight='bold', color="#1E293B", ha='center')
    ax.text(7.4, 1.8, "T_new = (1 - eta)*T_prev + eta*R_step", fontsize=9.5, fontweight='bold', color="#059669", ha='center')
    ax.text(7.4, 0.9, "Identifies culprit agent step in\nmetadata.db with 100% precision", fontsize=8, color="#64748B", ha='center')

    plt.tight_layout()
    path = os.path.join(assets_dir, "failure_attribution_equation_card.png")
    plt.savefig(path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Generated: {path}")

if __name__ == "__main__":
    generate_dag_flow()
    generate_formula_card()
