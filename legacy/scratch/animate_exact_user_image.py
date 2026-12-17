import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation

# Output paths
assets_dir = r"c:\Users\setty\OneDrive\Desktop\Final Year Project\DILS_PPT_Presentations\assets"
os.makedirs(assets_dir, exist_ok=True)
gif_path = os.path.join(assets_dir, "exact_workflow_animated.gif")

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'

fig, ax = plt.subplots(figsize=(12, 6.2), dpi=150)
fig.patch.set_facecolor('#FFFFFF')

# Exact step definitions from user image
steps_info = [
    {
        "id": 1,
        "title": "Step 1: Scheduling",
        "sub": "User gives query.",
        "bubble": '"Explain the relationship between\ntrust tracking and ECE"',
        "x": 0.6, "y": 4.5, "w": 4.6, "h": 1.2
    },
    {
        "id": 2,
        "title": "Step 2: Routing",
        "sub": "Planner breaks into tasks.",
        "bubble": "- find papers\n- generate explanation\n- add citations",
        "x": 6.4, "y": 3.7, "w": 4.8, "h": 1.25
    },
    {
        "id": 3,
        "title": "Step 3: Execution",
        "sub": "Worker agents execute\nsubtasks and return self-\nreported confidence.",
        "bubble": None,
        "x": 0.6, "y": 2.7, "w": 4.6, "h": 1.3
    },
    {
        "id": 4,
        "title": "Step 4: Gating",
        "sub": "DILS evaluates Trust, applies\nPlatt Scaling, and calculates the\nJoint Reliability Score.",
        "bubble": None,
        "x": 6.4, "y": 1.9, "w": 4.8, "h": 1.35
    },
    {
        "id": 5,
        "title": "Step 5: Diagnostics\n& Verification",
        "sub": "NLI claim checking.",
        "bubble": None,
        "x": 0.6, "y": 0.9, "w": 4.6, "h": 1.3
    },
    {
        "id": 6,
        "title": "Step 6: Compilation",
        "sub": "Final error-free, calibrated\nreport generated and returned.",
        "bubble": None,
        "x": 6.4, "y": 0.15, "w": 4.8, "h": 1.3
    }
]

def draw_exact_frame(frame_idx):
    ax.clear()
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.2)
    ax.axis('off')
    ax.set_facecolor('#FFFFFF')
    
    # Slide Title
    ax.text(6.0, 5.8, "Proposed Methodology: The 6-Phase Execution Workflow", fontsize=15, fontweight='bold', color="#0F172A", ha='center')

    # Draw Connections (Thick Teal Arrows exactly matching image)
    teal_color = "#0D9488"
    
    # Connector 1 -> 2
    ax.annotate('', xy=(6.35, 4.3), xytext=(5.25, 5.0), arrowprops=dict(arrowstyle="-|>", color=teal_color, lw=4.5, mutation_scale=15))
    # Connector 2 -> 3
    ax.annotate('', xy=(5.25, 3.35), xytext=(6.35, 4.1), arrowprops=dict(arrowstyle="-|>", color=teal_color, lw=4.5, mutation_scale=15))
    # Connector 3 -> 4
    ax.annotate('', xy=(6.35, 2.5), xytext=(5.25, 3.3), arrowprops=dict(arrowstyle="-|>", color=teal_color, lw=4.5, mutation_scale=15))
    # Connector 4 -> 5
    ax.annotate('', xy=(5.25, 1.55), xytext=(6.35, 2.3), arrowprops=dict(arrowstyle="-|>", color=teal_color, lw=4.5, mutation_scale=15))
    # Connector 5 -> 6
    ax.annotate('', xy=(6.35, 0.7), xytext=(5.25, 1.4), arrowprops=dict(arrowstyle="-|>", color=teal_color, lw=4.5, mutation_scale=15))

    # Retry Loop Arc (Bottom)
    arc_patch = patches.Arc((3.5, 0.7), 4.5, 1.0, angle=0, theta1=180, theta2=360, color=teal_color, lw=2, linestyle='-')
    ax.add_patch(arc_patch)
    ax.text(3.5, 0.05, "If wrong -> reject -> attribute failure -> feedback -> retry up to 4x", fontsize=7.5, fontweight='bold', color=teal_color, ha='center')

    # Draw Step Cards
    for step in steps_info:
        sid = step["id"]
        x, y, w, h = step["x"], step["y"], step["w"], step["h"]
        
        is_active = (sid == frame_idx + 1)
        is_passed = (sid < frame_idx + 1)

        if is_active:
            card_ec = "#0284C7"
            card_fc = "#E0F2FE"
            lw = 3.0
            num_ec = "#0284C7"
            num_fc = "#0284C7"
            num_tc = "#FFFFFF"
        elif is_passed:
            card_ec = "#0D9488"
            card_fc = "#F0FDF4"
            lw = 2.2
            num_ec = "#0D9488"
            num_fc = "#0D9488"
            num_tc = "#FFFFFF"
        else:
            card_ec = "#1E293B"
            card_fc = "#FFFFFF"
            lw = 1.8
            num_ec = "#1E293B"
            num_fc = "#FFFFFF"
            num_tc = "#1E293B"

        # Card shape
        card = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08", ec=card_ec, fc=card_fc, lw=lw)
        ax.add_patch(card)

        # Number Circle on Left Edge
        circle_cx = x + 0.4
        circle_cy = y + h/2.0
        num_circle = patches.Circle((circle_cx, circle_cy), 0.35, ec=num_ec, fc=num_fc, lw=2.0)
        ax.add_patch(num_circle)
        ax.text(circle_cx, circle_cy, str(sid), fontsize=13, fontweight='bold', color=num_tc, ha='center', va='center')

        # Title & Subtext
        ax.text(x + 0.95, y + h - 0.3, step["title"], fontsize=10.5, fontweight='bold', color="#0F172A")
        ax.text(x + 0.95, y + 0.25, step["sub"], fontsize=8.2, color="#334155", va='top')

        # Grey text bubbles
        if step["bubble"]:
            bx = x + 1.2
            by = y - 0.4
            b_box = patches.FancyBboxPatch((bx, by), 3.2, 0.42, boxstyle="round,pad=0.04", ec="#CBD5E1", fc="#E2E8F0")
            ax.add_patch(b_box)
            ax.text(bx + 1.6, by + 0.21, step["bubble"], fontsize=6.8, color="#475569", ha='center', va='center')

        # Step 6 Flag & Checkmark
        if sid == 6:
            ax.text(x + w - 0.45, y + 0.4, "✓🚩", fontsize=14, color=teal_color)

    # Glowing pulse packet traveling along active step arrow
    if frame_idx < 5:
        # Calculate moving pulse coordinate
        pulse_positions = [
            (5.8, 4.65), (5.8, 3.7), (5.8, 2.9), (5.8, 1.9), (5.8, 1.05)
        ]
        px, py = pulse_positions[frame_idx]
        pulse = patches.Circle((px, py), 0.16, ec="#0284C7", fc="#38BDF8", lw=2)
        ax.add_patch(pulse)

# Create 6-frame animation matching exact diagram
anim = animation.FuncAnimation(fig, draw_exact_frame, frames=6, interval=1600, repeat=True)
anim.save(gif_path, writer='pillow', fps=0.7)
plt.close()
print(f"SUCCESS: Exact diagram animated video generated at: {gif_path}")
