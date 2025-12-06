"""
Human Patterns - 6-Bit Encoding Analysis
Visual breakdown of all possible tap configurations
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.patches import Rectangle, FancyBboxPatch
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.patheffects as pe

# Style
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 10,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.facecolor': '#FAFAFA',
    'axes.facecolor': '#FAFAFA',
})

COLORS = {
    'bit_on': '#2E86AB',
    'bit_off': '#E8E8E8',
    'field_1': '#2E86AB',
    'field_2': '#A23B72',
    'field_3': '#F18F01',
    'field_4': '#2D6A4F',
    'field_5': '#7B2CBF',
    'field_6': '#C73E1D',
    'bg': '#FAFAFA',
    'text': '#1A1A1A',
    'grid': '#CCCCCC',
}

# ============================================================================
# 6-BIT CONFIGURATION OPTIONS
# ============================================================================

CONFIGS = {
    'A': {
        'name': '3 × 2-bit fields',
        'desc': 'Three 4-level gradients',
        'fields': [
            ('Energy', 2, '0-3'),
            ('Mood', 2, '0-3'),
            ('Focus', 2, '0-3'),
        ],
        'examples': ['Energy: Exhausted → High', 'Mood: Bad → Great', 'Focus: Scattered → Locked'],
        'taps': '1-4 taps per field, 3 fields',
        'max_taps': 12,
        'states': 64,
    },
    'B': {
        'name': '2 × 2-bit + 2 × 1-bit',
        'desc': 'Two gradients + two binary',
        'fields': [
            ('Energy', 2, '0-3'),
            ('Mood', 2, '0-3'),
            ('Caffeine', 1, 'Y/N'),
            ('Exercise', 1, 'Y/N'),
        ],
        'examples': ['Energy: 4 levels', 'Mood: 4 levels', 'Caffeine: Yes/No', 'Exercise: Yes/No'],
        'taps': '1-4 taps × 2, then 1-2 taps × 2',
        'max_taps': 12,
        'states': 64,
    },
    'C': {
        'name': '6 × 1-bit fields',
        'desc': 'Six binary yes/no',
        'fields': [
            ('Caffeine', 1, 'Y/N'),
            ('Exercise', 1, 'Y/N'),
            ('Outside', 1, 'Y/N'),
            ('Social', 1, 'Y/N'),
            ('Slept OK', 1, 'Y/N'),
            ('Meditated', 1, 'Y/N'),
        ],
        'examples': ['All behavioral inputs', 'Pure habit tracking', 'Yes/No only'],
        'taps': '1-2 taps × 6 fields',
        'max_taps': 12,
        'states': 64,
    },
    'D': {
        'name': '1 × 3-bit + 1 × 2-bit + 1 × 1-bit',
        'desc': 'High-res mood + gradient + binary',
        'fields': [
            ('Mood', 3, '0-7'),
            ('Energy', 2, '0-3'),
            ('Exercised', 1, 'Y/N'),
        ],
        'examples': ['Mood: 8 levels (fine-grained)', 'Energy: 4 levels', 'Exercise: binary'],
        'taps': '1-8 taps, then 1-4, then 1-2',
        'max_taps': 14,
        'states': 64,
    },
    'E': {
        'name': '2 × 3-bit fields',
        'desc': 'Two 8-level gradients',
        'fields': [
            ('Wellbeing', 3, '0-7'),
            ('Productivity', 3, '0-7'),
        ],
        'examples': ['Wellbeing: 8 fine levels', 'Productivity: 8 fine levels', 'Fewer fields, more resolution'],
        'taps': '1-8 taps × 2 fields',
        'max_taps': 16,
        'states': 64,
    },
    'F': {
        'name': '1 × 4-bit + 1 × 2-bit',
        'desc': 'Ultra-high-res + standard',
        'fields': [
            ('Mood', 4, '0-15'),
            ('Energy', 2, '0-3'),
        ],
        'examples': ['Mood: 16 levels (clinical precision)', 'Energy: 4 levels', 'One deep metric'],
        'taps': '1-16 taps, then 1-4',
        'max_taps': 20,
        'states': 64,
    },
}

# ============================================================================
# VISUALIZATION FUNCTIONS
# ============================================================================

def draw_bit_layout(ax, config_key):
    """Draw the 6-bit layout for a configuration."""
    config = CONFIGS[config_key]
    fields = config['fields']

    ax.set_xlim(0, 6)
    ax.set_ylim(0, 2)
    ax.set_aspect('equal')
    ax.axis('off')

    # Draw 6 bit boxes
    bit_idx = 0
    field_colors = [COLORS['field_1'], COLORS['field_2'], COLORS['field_3'],
                    COLORS['field_4'], COLORS['field_5'], COLORS['field_6']]

    for field_idx, (name, bits, scale) in enumerate(fields):
        color = field_colors[field_idx % len(field_colors)]

        for b in range(bits):
            x = bit_idx + 0.1
            rect = FancyBboxPatch((x, 0.5), 0.8, 1,
                                  boxstyle="round,pad=0.02,rounding_size=0.1",
                                  facecolor=color, edgecolor='white', linewidth=2)
            ax.add_patch(rect)

            # Bit number
            ax.text(x + 0.4, 0.2, f'b{5-bit_idx}', ha='center', fontsize=7, color=COLORS['grid'])

            bit_idx += 1

        # Field label
        mid_x = bit_idx - bits/2
        ax.text(mid_x, 1.7, name, ha='center', fontsize=9, fontweight='bold', color=color)
        ax.text(mid_x, 1.45, f'({scale})', ha='center', fontsize=7, color=COLORS['text'])


def plot_all_configs(save_path='chart_16_bit_configurations.png'):
    """Main visualization of all 6-bit configurations."""

    fig = plt.figure(figsize=(16, 20))
    gs = GridSpec(7, 2, figure=fig, height_ratios=[0.8, 1, 1, 1, 1, 1, 1], hspace=0.4, wspace=0.3)

    # Title
    ax_title = fig.add_subplot(gs[0, :])
    ax_title.axis('off')
    ax_title.text(0.5, 0.7, '6-BIT ENCODING: Configuration Space',
                  fontsize=18, fontweight='bold', ha='center', transform=ax_title.transAxes)
    ax_title.text(0.5, 0.3, '6 bits = 64 possible states per entry | Same storage, different information structures',
                  fontsize=12, ha='center', transform=ax_title.transAxes, color=COLORS['text'])

    # Draw each config
    for idx, (key, config) in enumerate(CONFIGS.items()):
        row = idx // 2 + 1
        col = idx % 2

        ax = fig.add_subplot(gs[row, col])

        # Background
        ax.set_facecolor('#F5F5F5')
        for spine in ax.spines.values():
            spine.set_visible(False)

        ax.set_xlim(0, 10)
        ax.set_ylim(0, 8)
        ax.set_aspect('equal')
        ax.axis('off')

        # Config label
        ax.text(0.2, 7.5, f'CONFIG {key}', fontsize=14, fontweight='bold', color=COLORS['text'])
        ax.text(0.2, 6.8, config['name'], fontsize=11, color=COLORS['field_1'])
        ax.text(0.2, 6.2, config['desc'], fontsize=9, color=COLORS['text'], style='italic')

        # Draw bit boxes
        fields = config['fields']
        field_colors = [COLORS['field_1'], COLORS['field_2'], COLORS['field_3'],
                        COLORS['field_4'], COLORS['field_5'], COLORS['field_6']]

        bit_idx = 0
        y_bits = 5

        for field_idx, (name, bits, scale) in enumerate(fields):
            color = field_colors[field_idx]

            for b in range(bits):
                x = 0.3 + bit_idx * 1.1
                rect = FancyBboxPatch((x, y_bits), 0.9, 0.9,
                                      boxstyle="round,pad=0.02,rounding_size=0.1",
                                      facecolor=color, edgecolor='white', linewidth=2, alpha=0.85)
                ax.add_patch(rect)
                bit_idx += 1

            # Field label below bits
            mid_x = 0.3 + (bit_idx - bits/2) * 1.1 - 0.55
            ax.text(mid_x, y_bits - 0.5, f'{name}', ha='center', fontsize=8, fontweight='bold', color=color)
            ax.text(mid_x, y_bits - 0.9, f'{scale}', ha='center', fontsize=7, color=COLORS['text'])

        # Stats box
        ax.text(0.2, 3.2, f'Fields: {len(fields)}', fontsize=9, color=COLORS['text'])
        ax.text(0.2, 2.7, f'Max taps: {config["max_taps"]}', fontsize=9, color=COLORS['text'])
        ax.text(0.2, 2.2, f'States: {config["states"]}', fontsize=9, color=COLORS['text'])

        # Examples
        ax.text(0.2, 1.5, 'Use case:', fontsize=8, fontweight='bold', color=COLORS['text'])
        for i, ex in enumerate(config['examples'][:2]):
            ax.text(0.4, 1.0 - i*0.4, f'• {ex}', fontsize=8, color=COLORS['text'])

    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


def plot_storage_over_time(save_path='chart_17_storage_timeline.png'):
    """Visualize data accumulation over time."""

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Entry size calculation
    # 6 bits = 1 byte (padded), or pack 4 entries into 3 bytes
    # With timestamp: 4 bytes timestamp + 1 byte data = 5 bytes per entry

    bytes_per_entry = 5
    entries_per_day_options = [1, 3, 8, 24]  # Once, 3x daily, every 2 hours, hourly

    # === Storage growth over time ===
    ax = axes[0, 0]

    days = np.arange(1, 366)

    for epd in entries_per_day_options:
        total_bytes = days * epd * bytes_per_entry
        total_kb = total_bytes / 1024
        label = f'{epd}x/day' if epd > 1 else '1x/day'
        ax.plot(days, total_kb, linewidth=2, label=label)

    ax.set_xlabel('Days', fontsize=10)
    ax.set_ylabel('Storage (KB)', fontsize=10)
    ax.set_title('Data Accumulation: 1 Year', fontsize=12, fontweight='bold')
    ax.legend(loc='upper left', fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0, 365)

    # Reference lines
    ax.axhline(1, color=COLORS['grid'], linestyle='--', alpha=0.5)
    ax.text(370, 1, '1 KB', fontsize=8, va='center')
    ax.axhline(10, color=COLORS['grid'], linestyle='--', alpha=0.5)
    ax.text(370, 10, '10 KB', fontsize=8, va='center')

    # === Long-term storage (decades) ===
    ax = axes[0, 1]

    years = np.arange(1, 51)

    for epd in [1, 3, 8]:
        total_bytes = years * 365 * epd * bytes_per_entry
        total_kb = total_bytes / 1024
        label = f'{epd}x/day'
        ax.plot(years, total_kb, linewidth=2, label=label)

    ax.set_xlabel('Years', fontsize=10)
    ax.set_ylabel('Storage (KB)', fontsize=10)
    ax.set_title('Data Accumulation: 50 Years (Lifetime)', fontsize=12, fontweight='bold')
    ax.legend(loc='upper left', fontsize=9)
    ax.grid(True, alpha=0.3)

    # Reference comparisons
    ax.axhline(100, color=COLORS['field_2'], linestyle='--', alpha=0.7)
    ax.text(51, 100, '100 KB\n(< 1 photo)', fontsize=8, va='center', color=COLORS['field_2'])
    ax.axhline(500, color=COLORS['field_3'], linestyle='--', alpha=0.7)
    ax.text(51, 500, '500 KB\n(1 small image)', fontsize=8, va='center', color=COLORS['field_3'])

    # === Entry count over time ===
    ax = axes[1, 0]

    months = np.arange(1, 13)
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    for epd in entries_per_day_options:
        entries = months * 30 * epd
        ax.bar(months + (entries_per_day_options.index(epd) - 1.5) * 0.2, entries,
               width=0.18, label=f'{epd}x/day', alpha=0.8)

    ax.set_xlabel('Month', fontsize=10)
    ax.set_ylabel('Total Entries', fontsize=10)
    ax.set_title('Data Points Collected: 1 Year', fontsize=12, fontweight='bold')
    ax.set_xticks(months)
    ax.set_xticklabels(month_names, fontsize=8)
    ax.legend(loc='upper left', fontsize=9)
    ax.grid(True, alpha=0.3, axis='y')

    # === Information content comparison ===
    ax = axes[1, 1]

    # Compare what you get with different configs over 90 days at 3x/day
    configs_compare = {
        'A: 3×2-bit\n(Energy, Mood, Focus)': {
            'dimensions': 3,
            'resolution_bits': 6,
            'total_states': 64,
        },
        'B: 2×2-bit + 2×1-bit\n(Gradients + Binary)': {
            'dimensions': 4,
            'resolution_bits': 6,
            'total_states': 64,
        },
        'C: 6×1-bit\n(6 Binary habits)': {
            'dimensions': 6,
            'resolution_bits': 6,
            'total_states': 64,
        },
        'E: 2×3-bit\n(2 High-res metrics)': {
            'dimensions': 2,
            'resolution_bits': 6,
            'total_states': 64,
        },
    }

    x = np.arange(len(configs_compare))
    dims = [c['dimensions'] for c in configs_compare.values()]
    names = list(configs_compare.keys())

    bars = ax.bar(x, dims, color=[COLORS['field_1'], COLORS['field_2'], COLORS['field_3'], COLORS['field_4']], alpha=0.8)

    ax.set_ylabel('Dimensions Captured', fontsize=10)
    ax.set_title('Dimensionality vs Resolution Trade-off', fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=8, ha='center')
    ax.grid(True, alpha=0.3, axis='y')

    # Add resolution annotation
    for i, (bar, name) in enumerate(zip(bars, configs_compare.keys())):
        config = configs_compare[name]
        avg_bits = 6 / config['dimensions']
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
               f'{avg_bits:.1f} bits/dim', ha='center', fontsize=8, fontweight='bold')

    fig.suptitle('6-BIT ENCODING: Storage & Information Analysis', fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


def plot_tap_effort_analysis(save_path='chart_18_tap_effort.png'):
    """Analyze tap effort vs information for each config."""

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    # === Taps per entry ===
    ax = axes[0]

    configs_ordered = ['A', 'B', 'C', 'D', 'E', 'F']
    max_taps = [CONFIGS[k]['max_taps'] for k in configs_ordered]
    avg_taps = [CONFIGS[k]['max_taps'] * 0.6 for k in configs_ordered]  # Assume average ~60% of max
    min_taps = [len(CONFIGS[k]['fields']) for k in configs_ordered]  # At least 1 tap per field

    x = np.arange(len(configs_ordered))
    width = 0.25

    ax.bar(x - width, min_taps, width, label='Minimum (all 1s)', color=COLORS['field_4'], alpha=0.7)
    ax.bar(x, avg_taps, width, label='Average (~60%)', color=COLORS['field_1'], alpha=0.7)
    ax.bar(x + width, max_taps, width, label='Maximum (all max)', color=COLORS['field_2'], alpha=0.7)

    ax.set_xlabel('Configuration', fontsize=10)
    ax.set_ylabel('Taps per Entry', fontsize=10)
    ax.set_title('Tap Effort by Configuration', fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([f'Config {k}' for k in configs_ordered], fontsize=9)
    ax.legend(loc='upper left', fontsize=8)
    ax.grid(True, alpha=0.3, axis='y')

    # === Time to complete entry ===
    ax = axes[1]

    # Assume 0.3s per tap + 1s pause between fields
    time_per_tap = 0.3
    pause_per_field = 1.0

    times_min = []
    times_avg = []
    times_max = []

    for k in configs_ordered:
        n_fields = len(CONFIGS[k]['fields'])
        pauses = (n_fields - 1) * pause_per_field

        times_min.append(min_taps[configs_ordered.index(k)] * time_per_tap + pauses)
        times_avg.append(avg_taps[configs_ordered.index(k)] * time_per_tap + pauses)
        times_max.append(max_taps[configs_ordered.index(k)] * time_per_tap + pauses)

    ax.bar(x - width, times_min, width, label='Minimum', color=COLORS['field_4'], alpha=0.7)
    ax.bar(x, times_avg, width, label='Average', color=COLORS['field_1'], alpha=0.7)
    ax.bar(x + width, times_max, width, label='Maximum', color=COLORS['field_2'], alpha=0.7)

    ax.axhline(5, color=COLORS['grid'], linestyle='--', alpha=0.7)
    ax.text(5.7, 5.2, '5 sec target', fontsize=8)

    ax.set_xlabel('Configuration', fontsize=10)
    ax.set_ylabel('Time (seconds)', fontsize=10)
    ax.set_title('Entry Time by Configuration', fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([f'Config {k}' for k in configs_ordered], fontsize=9)
    ax.legend(loc='upper left', fontsize=8)
    ax.grid(True, alpha=0.3, axis='y')

    # === Information efficiency (bits per tap) ===
    ax = axes[2]

    bits_per_avg_tap = [6 / avg_taps[i] for i in range(len(configs_ordered))]

    bars = ax.bar(x, bits_per_avg_tap, color=COLORS['field_1'], alpha=0.8)

    for bar, val in zip(bars, bits_per_avg_tap):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02,
               f'{val:.2f}', ha='center', fontsize=9, fontweight='bold')

    ax.set_xlabel('Configuration', fontsize=10)
    ax.set_ylabel('Bits per Tap', fontsize=10)
    ax.set_title('Information Efficiency', fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([f'Config {k}' for k in configs_ordered], fontsize=9)
    ax.grid(True, alpha=0.3, axis='y')
    ax.set_ylim(0, 1.2)

    fig.suptitle('TAP EFFORT vs INFORMATION TRADE-OFF', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


def plot_state_space_comparison(save_path='chart_19_state_space_visual.png'):
    """Visual comparison of state spaces for different configs."""

    fig = plt.figure(figsize=(16, 10))
    gs = GridSpec(2, 3, figure=fig, hspace=0.35, wspace=0.25)

    # Config A: 3 dimensions × 4 levels = 4×4×4 = 64 states
    ax = fig.add_subplot(gs[0, 0], projection='3d')
    ax.set_title('Config A: 4×4×4 cube\n(Energy × Mood × Focus)', fontsize=10, fontweight='bold')

    # Create 4×4×4 grid
    for e in range(4):
        for m in range(4):
            for f in range(4):
                alpha = 0.3 + 0.7 * (e + m + f) / 9
                ax.scatter(e, m, f, c=COLORS['field_1'], s=50, alpha=alpha)

    ax.set_xlabel('Energy')
    ax.set_ylabel('Mood')
    ax.set_zlabel('Focus')
    ax.set_xticks([0, 1, 2, 3])
    ax.set_yticks([0, 1, 2, 3])
    ax.set_zticks([0, 1, 2, 3])

    # Config C: 6 dimensions × 2 levels = 2^6 = 64 states (hypercube)
    ax = fig.add_subplot(gs[0, 1])
    ax.set_title('Config C: 2⁶ hypercube\n(6 binary dimensions)', fontsize=10, fontweight='bold')

    # Show as matrix of binary states
    states = np.arange(64)
    binary_matrix = np.array([[(s >> i) & 1 for i in range(6)] for s in states])

    ax.imshow(binary_matrix.T, cmap='Blues', aspect='auto')
    ax.set_xlabel('State index (0-63)')
    ax.set_ylabel('Dimension')
    ax.set_yticks(range(6))
    ax.set_yticklabels(['Caffeine', 'Exercise', 'Outside', 'Social', 'Sleep', 'Meditate'], fontsize=8)

    # Config E: 2 dimensions × 8 levels = 8×8 = 64 states
    ax = fig.add_subplot(gs[0, 2])
    ax.set_title('Config E: 8×8 grid\n(Wellbeing × Productivity)', fontsize=10, fontweight='bold')

    # Create 8×8 grid
    for w in range(8):
        for p in range(8):
            color_val = (w + p) / 14
            ax.scatter(w, p, c=plt.cm.viridis(color_val), s=80, edgecolor='white', linewidth=0.5)

    ax.set_xlabel('Wellbeing (0-7)')
    ax.set_ylabel('Productivity (0-7)')
    ax.set_xticks(range(8))
    ax.set_yticks(range(8))
    ax.grid(True, alpha=0.3)
    ax.set_aspect('equal')

    # Config F: 16 × 4 = 64 states
    ax = fig.add_subplot(gs[1, 0])
    ax.set_title('Config F: 16×4 rectangle\n(Mood[16] × Energy[4])', fontsize=10, fontweight='bold')

    for m in range(16):
        for e in range(4):
            color_val = (m + e*4) / 19
            ax.scatter(m, e, c=plt.cm.plasma(color_val), s=100, edgecolor='white', linewidth=0.5)

    ax.set_xlabel('Mood (0-15)')
    ax.set_ylabel('Energy (0-3)')
    ax.set_xticks(range(0, 16, 2))
    ax.set_yticks(range(4))
    ax.grid(True, alpha=0.3)

    # Comparison summary
    ax = fig.add_subplot(gs[1, 1:])
    ax.axis('off')

    summary_text = """
    ┌─────────────────────────────────────────────────────────────────────────────────┐
    │                        STATE SPACE GEOMETRY COMPARISON                          │
    ├─────────────────────────────────────────────────────────────────────────────────┤
    │                                                                                 │
    │  Config A (3×2-bit):    4 × 4 × 4 = 64 states    │  3D cube in state space     │
    │                         Shape: CUBE              │  Good for: Correlated       │
    │                                                  │  gradients (E↔M↔F)          │
    │  ─────────────────────────────────────────────────────────────────────────────  │
    │                                                                                 │
    │  Config C (6×1-bit):    2 × 2 × 2 × 2 × 2 × 2    │  6D hypercube               │
    │                         Shape: HYPERCUBE         │  Good for: Independent      │
    │                         = 64 states              │  binary behaviors           │
    │  ─────────────────────────────────────────────────────────────────────────────  │
    │                                                                                 │
    │  Config E (2×3-bit):    8 × 8 = 64 states        │  2D high-res grid           │
    │                         Shape: SQUARE            │  Good for: Deep focus on    │
    │                                                  │  2 key metrics              │
    │  ─────────────────────────────────────────────────────────────────────────────  │
    │                                                                                 │
    │  Config F (4-bit+2-bit): 16 × 4 = 64 states      │  Asymmetric rectangle       │
    │                         Shape: RECTANGLE         │  Good for: One metric with  │
    │                                                  │  clinical precision         │
    │                                                                                 │
    ├─────────────────────────────────────────────────────────────────────────────────┤
    │  KEY INSIGHT: Same 64 states, different SHAPES of possibility space.           │
    │               Choose based on what relationships you want to capture.          │
    └─────────────────────────────────────────────────────────────────────────────────┘
    """

    ax.text(0.5, 0.5, summary_text, fontsize=9, fontfamily='monospace',
           ha='center', va='center', transform=ax.transAxes,
           bbox=dict(boxstyle='round', facecolor='white', edgecolor=COLORS['grid']))

    fig.suptitle('6-BIT STATE SPACE: Same Storage, Different Geometries',
                 fontsize=14, fontweight='bold', y=0.98)

    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


def plot_data_over_time_visual(save_path='chart_20_data_accumulation_visual.png'):
    """Visual representation of data accumulation."""

    fig = plt.figure(figsize=(16, 12))
    gs = GridSpec(3, 1, figure=fig, height_ratios=[1.5, 1, 1], hspace=0.3)

    # === Timeline visualization ===
    ax = fig.add_subplot(gs[0])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Draw timeline
    ax.plot([5, 95], [5, 5], color=COLORS['text'], linewidth=2)

    # Time markers
    markers = [
        (5, '1 Day', '3 entries\n15 bytes'),
        (15, '1 Week', '21 entries\n105 bytes'),
        (30, '1 Month', '90 entries\n450 bytes'),
        (50, '1 Year', '1,095 entries\n5.3 KB'),
        (70, '10 Years', '10,950 entries\n53 KB'),
        (90, '50 Years', '54,750 entries\n267 KB'),
    ]

    for x, label, stats in markers:
        ax.plot([x, x], [4.5, 5.5], color=COLORS['text'], linewidth=2)
        ax.text(x, 6.5, label, ha='center', fontsize=10, fontweight='bold')
        ax.text(x, 3.5, stats, ha='center', fontsize=8, color=COLORS['field_1'])

        # Visual data accumulation (dots)
        n_dots = min(int((x - 5) / 3) + 1, 20)
        for i in range(n_dots):
            dot_x = x - 1 + (i % 5) * 0.4
            dot_y = 1.5 + (i // 5) * 0.4
            ax.scatter(dot_x, dot_y, s=15, c=COLORS['field_1'], alpha=0.6)

    ax.text(50, 9, 'DATA TIMELINE: 3 entries/day @ 5 bytes each', ha='center',
           fontsize=12, fontweight='bold')

    # === What fits in common storage ===
    ax = fig.add_subplot(gs[1])
    ax.axis('off')

    comparisons = """
    ┌────────────────────────────────────────────────────────────────────────────────────────────┐
    │                              STORAGE PERSPECTIVE                                           │
    ├────────────────────────────────────────────────────────────────────────────────────────────┤
    │                                                                                            │
    │   📱 1 iPhone Photo (3 MB)     =   600 YEARS of 3x daily tracking                         │
    │                                                                                            │
    │   📧 1 Email (75 KB avg)       =   14 YEARS of 3x daily tracking                          │
    │                                                                                            │
    │   🐦 1 Tweet (max 500 bytes)   =   100 DAYS of 3x daily tracking                          │
    │                                                                                            │
    │   💾 1 Floppy Disk (1.44 MB)   =   288 YEARS of 3x daily tracking                         │
    │                                                                                            │
    │   📄 This document (~50 KB)    =   10 YEARS of 3x daily tracking                          │
    │                                                                                            │
    ├────────────────────────────────────────────────────────────────────────────────────────────┤
    │   YOUR ENTIRE EMOTIONAL HISTORY fits in less space than a single photo.                   │
    └────────────────────────────────────────────────────────────────────────────────────────────┘
    """

    ax.text(0.5, 0.5, comparisons, fontsize=10, fontfamily='monospace',
           ha='center', va='center', transform=ax.transAxes)

    # === Bits to bytes to meaning ===
    ax = fig.add_subplot(gs[2])
    ax.axis('off')

    encoding_text = """
    ┌────────────────────────────────────────────────────────────────────────────────────────────┐
    │                              FROM BITS TO MEANING                                          │
    ├────────────────────────────────────────────────────────────────────────────────────────────┤
    │                                                                                            │
    │   1 TAP SESSION                                                                            │
    │   ─────────────                                                                            │
    │   │ Energy: tap tap tap    │ = 3 = binary 11                                              │
    │   │ Mood:   tap tap        │ = 2 = binary 10                                              │
    │   │ Focus:  tap            │ = 1 = binary 01                                              │
    │   └────────────────────────┘                                                              │
    │                                                                                            │
    │   ENCODED:  [11][10][01][00] = 11100100 = 0xE4 = 228                                       │
    │             └──────────────────────────────────────┘                                       │
    │                          6 bits used, 2 bits padding                                       │
    │                                                                                            │
    │   STORED:   [4-byte timestamp][1-byte data] = 5 bytes total                               │
    │             2024-12-06 14:30  │    228                                                     │
    │                                                                                            │
    │   DECODED:  "On Dec 6 at 2:30pm: High energy, good mood, low focus"                       │
    │                                                                                            │
    └────────────────────────────────────────────────────────────────────────────────────────────┘
    """

    ax.text(0.5, 0.5, encoding_text, fontsize=10, fontfamily='monospace',
           ha='center', va='center', transform=ax.transAxes)

    fig.suptitle('6-BIT ENCODING: Data Accumulation Over Time', fontsize=14, fontweight='bold', y=0.98)

    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    print("=" * 60)
    print("6-BIT ENCODING ANALYSIS")
    print("=" * 60)
    print()

    print("Generating visualizations...")
    print("-" * 40)

    plot_all_configs()
    plot_storage_over_time()
    plot_tap_effort_analysis()
    plot_state_space_comparison()
    plot_data_over_time_visual()

    print()
    print("=" * 60)
    print("All encoding analysis charts generated!")
    print("=" * 60)
