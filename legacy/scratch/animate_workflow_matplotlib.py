import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation

# Output paths
assets_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations\assets"
os.makedirs(assets_dir, exist_ok=True)
gif_path = os.path.join(assets_dir, "workflow_live_execution.gif")

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

fig, ax = plt.subplots(figsize=(12, 6.5), dpi=150)
fig.patch.set_facecolor('#0F172A')

steps_data = [
    ("Step 1: Scheduling", "User query entry: 'Explain trust tracking vs ECE'", "#EFF6FF", "#1D4E89"),
    ("Step 2: Routing", "PlannerAgent breaks into subtask DAG (Retrieval, Synthesis)", "#F0F9FF", "#0284C7"),
    ("Step 3: Execution", "Worker agents (Llama-8B, Step-Flash, Nemotron) execute", "#EFF6FF", "#1D4E89"),
    ("Step 4: Gating", "Platt Scaling applied (ECE=0.29, JRS=0.803 ACCEPT)", "#F0F9FF", "#0284C7"),
    ("Step 5: Verification", "VerificationAgent audits claims against 28-paper corpus", "#EFF6FF", "#1D4E89"),
    ("Step 6: Compilation", "Final calibrated IEEE report generated & returned", "#ECFDF5", "#059669")
]

logs_history = [
    "Step 1: Received user query. Intent analyzed as Technical Domain synthesis.",
    "Step 2: Planner decomposed into 3 subtasks (Retrieval, Synthesis, Citation).",
    "Step 3: Worker agents (Llama-8B, Step-Flash, Nemotron) executed subtasks.",
    "Step 4: Platt Scaling applied: logit z=2.76, C_calib=0.941. Joint score=0.803 (ACCEPT).",
    "Step 5: VerificationAgent audited 4 claims against 28-paper corpus (0 errors).",
    "Step 6: Compiled error-free calibrated report. Workflow complete (100%)."
]

def draw_frame(frame_idx):
    ax.clear()
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.5)
    ax.axis('off')
    ax.set_facecolor('#0F172A')
    
    # Title
    ax.text(6, 6.1, "DILS 6-PHASE TOPOLOGICAL DAG WORKFLOW EXECUTION", fontsize=12, fontweight='bold', color="#38BDF8", ha='center')
    ax.text(6, 5.75, "Step-by-step real-time animation of agent routing, gating, & NLI verification", fontsize=8.5, color="#94A3B8", ha='center')

    # Draw steps
    for i, (title, desc, bg, border) in enumerate(steps_data):
        row = i // 2
        col = i % 2
        
        x = 0.6 + col * 5.7
        y = 4.2 - row * 1.35
        
        is_active = (i == frame_idx)
        is_passed = (i < frame_idx)
        
        if is_active:
            box_ec = "#38BDF8"
            box_fc = "#1E293B"
            lw = 3
            num_bg = "#38BDF8"
            num_tc = "#0F172A"
            title_color = "#38BDF8"
            badge_text = "RUNNING"
            badge_bg = "#0284C7"
        elif is_passed:
            box_ec = "#10B981"
            box_fc = "#064E3B"
            lw = 2
            num_bg = "#10B981"
            num_tc = "#0F172A"
            title_color = "#34D399"
            badge_text = "PASSED"
            badge_bg = "#059669"
        else:
            box_ec = "#334155"
            box_fc = "#1E293B"
            lw = 1.5
            num_bg = "#334155"
            num_tc = "#94A3B8"
            title_color = "#F8FAFC"
            badge_text = "IDLE"
            badge_bg = "#334155"

        # Container Card
        card = patches.FancyBboxPatch((x, y), 5.1, 1.15, boxstyle="round,pad=0.08", ec=box_ec, fc=box_fc, lw=lw)
        ax.add_patch(card)
        
        # Step Number Circle
        num_circle = patches.Circle((x + 0.45, y + 0.575), 0.3, ec=box_ec, fc=num_bg, lw=1.5)
        ax.add_patch(num_circle)
        ax.text(x + 0.45, y + 0.575, str(i + 1), fontsize=11, fontweight='bold', color=num_tc, ha='center', va='center')
        
        # Step Title & Description
        ax.text(x + 0.9, y + 0.75, title, fontsize=9.5, fontweight='bold', color=title_color)
        ax.text(x + 0.9, y + 0.35, desc, fontsize=7.5, color="#94A3B8")
        
        # Status Badge
        badge = patches.FancyBboxPatch((x + 4.15, y + 0.75), 0.8, 0.25, boxstyle="round,pad=0.04", ec=badge_bg, fc=badge_bg)
        ax.add_patch(badge)
        ax.text(x + 4.55, y + 0.875, badge_text, fontsize=6.5, fontweight='bold', color="#FFFFFF", ha='center', va='center')

    # Telemetry Log Panel (Bottom)
    log_panel = patches.FancyBboxPatch((0.6, 0.25), 10.8, 1.0, boxstyle="round,pad=0.08", ec="#334155", fc="#1E293B", lw=1.5)
    ax.add_patch(log_panel)
    ax.text(0.8, 1.0, "REAL-TIME EXECUTION LOG:", fontsize=8, fontweight='bold', color="#38BDF8")
    
    current_log = logs_history[frame_idx] if frame_idx < len(logs_history) else logs_history[-1]
    ax.text(0.8, 0.6, f"> {current_log}", fontsize=8.5, fontweight='bold', color="#10B981")
    ax.text(0.8, 0.35, f"Metrics: Trust Score T_i=0.853 | Platt Calibrated Conf C=0.941 | ECE=0.29 | Status=ACCEPT", fontsize=7.5, color="#94A3B8")

# Create Animation (6 steps, 1 frame per step)
anim = animation.FuncAnimation(fig, draw_frame, frames=6, interval=1800, repeat=True)

# Save as Animated GIF
anim.save(gif_path, writer='pillow', fps=0.6)
plt.close()
print(f"SUCCESS: Animated workflow video generated at: {gif_path}")
