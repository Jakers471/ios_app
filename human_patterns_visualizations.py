"""
Human Patterns - Scientific Visualization Suite
Professional-grade charts for life pattern analysis
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.gridspec import GridSpec
from datetime import datetime, timedelta
from scipy import stats
from scipy.ndimage import gaussian_filter1d
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# SCIENTIFIC COLOR PALETTE
# ============================================================================
COLORS = {
    'energy': '#2E86AB',      # Steel blue
    'mood': '#A23B72',        # Deep rose
    'stress': '#F18F01',      # Amber
    'focus': '#C73E1D',       # Burnt sienna
    'bg': '#FAFAFA',          # Off-white
    'grid': '#E0E0E0',        # Light gray
    'text': '#1A1A1A',        # Near black
    'accent': '#4A4A4A',      # Dark gray
    'positive': '#2D6A4F',    # Forest green
    'negative': '#9D0208',    # Deep red
}

# Scientific colormap for heatmaps
SCIENTIFIC_CMAP = LinearSegmentedColormap.from_list(
    'scientific', ['#0A2463', '#3E92CC', '#FFFAFF', '#D8315B', '#1E1B18']
)

DIVERGING_CMAP = LinearSegmentedColormap.from_list(
    'diverging', ['#2166AC', '#67A9CF', '#D1E5F0', '#F7F7F7', '#FDDBC7', '#EF8A62', '#B2182B']
)

# ============================================================================
# STYLE CONFIGURATION
# ============================================================================
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'font.size': 10,
    'axes.titlesize': 12,
    'axes.titleweight': 'bold',
    'axes.labelsize': 10,
    'axes.labelweight': 'medium',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.linewidth': 0.8,
    'axes.grid': True,
    'grid.alpha': 0.3,
    'grid.linewidth': 0.5,
    'xtick.labelsize': 9,
    'ytick.labelsize': 9,
    'legend.fontsize': 9,
    'legend.framealpha': 0.9,
    'figure.facecolor': COLORS['bg'],
    'axes.facecolor': COLORS['bg'],
    'savefig.facecolor': COLORS['bg'],
    'savefig.dpi': 150,
})

# ============================================================================
# DATA GENERATION - 3 MONTHS OF REALISTIC PATTERNS
# ============================================================================
def generate_realistic_data(start_date, days=90, entries_per_day=3):
    """Generate 3 months of realistic human state data with patterns."""

    np.random.seed(42)
    data = []

    for day in range(days):
        current_date = start_date + timedelta(days=day)
        day_of_week = current_date.weekday()
        week_of_month = (current_date.day - 1) // 7
        month = current_date.month

        # Base patterns
        is_weekend = day_of_week >= 5
        is_monday = day_of_week == 0
        is_friday = day_of_week == 4

        # Seasonal effect (slight depression in winter months)
        seasonal_mod = 0.3 * np.sin(2 * np.pi * (day - 45) / 90)

        # Weekly cycle
        weekly_mod = 0.2 * np.sin(2 * np.pi * day_of_week / 7)

        # Monthly burnout pattern (energy dips end of month)
        monthly_mod = -0.3 if week_of_month == 3 else 0.1 if week_of_month == 0 else 0

        for entry_idx, (hour, period) in enumerate([(8, 'morning'), (14, 'afternoon'), (20, 'evening')]):
            timestamp = current_date.replace(hour=hour, minute=np.random.randint(0, 60))

            # Time-of-day patterns
            if period == 'morning':
                time_energy = 0.4 if not is_weekend else -0.2
                time_focus = 0.5
                time_stress = 0.2 if is_monday else -0.1
            elif period == 'afternoon':
                time_energy = -0.3  # Afternoon dip
                time_focus = 0.0
                time_stress = 0.3
            else:  # evening
                time_energy = -0.2
                time_focus = -0.4
                time_stress = -0.2 if is_friday or is_weekend else 0.1

            # Calculate base values with all patterns
            base_energy = 1.8 + time_energy + weekly_mod + monthly_mod + seasonal_mod
            base_mood = 2.0 + 0.5 * (base_energy - 1.8) + (0.3 if is_weekend else 0) + seasonal_mod
            base_stress = 1.5 - 0.3 * (base_mood - 2.0) + time_stress + (-0.5 if is_weekend else 0.2)
            base_focus = 1.7 + time_focus + 0.3 * (base_energy - 1.8)

            # Add autocorrelation (states tend to persist)
            if data:
                prev = data[-1]
                base_energy = 0.7 * base_energy + 0.3 * prev['energy']
                base_mood = 0.6 * base_mood + 0.4 * prev['mood']
                base_stress = 0.5 * base_stress + 0.5 * prev['stress']
                base_focus = 0.6 * base_focus + 0.4 * prev['focus']

            # Add random noise and clamp to 0-3
            energy = int(np.clip(np.round(base_energy + np.random.normal(0, 0.4)), 0, 3))
            mood = int(np.clip(np.round(base_mood + np.random.normal(0, 0.4)), 0, 3))
            stress = int(np.clip(np.round(base_stress + np.random.normal(0, 0.5)), 0, 3))
            focus = int(np.clip(np.round(base_focus + np.random.normal(0, 0.4)), 0, 3))

            # Behavioral inputs (1-bit)
            caffeine = 1 if (period == 'morning' and np.random.random() > 0.2) else (1 if np.random.random() > 0.7 else 0)
            exercised = 1 if (np.random.random() > 0.6 and period != 'evening') else 0
            outside = 1 if (np.random.random() > 0.4 or is_weekend) else 0

            data.append({
                'timestamp': timestamp,
                'energy': energy,
                'mood': mood,
                'stress': stress,
                'focus': focus,
                'caffeine': caffeine,
                'exercised': exercised,
                'outside': outside,
                'day_of_week': day_of_week,
                'hour': hour,
                'period': period,
            })

    return pd.DataFrame(data)

# ============================================================================
# VISUALIZATION FUNCTIONS
# ============================================================================

def plot_timeseries_overview(df, save_path='chart_01_timeseries_overview.png'):
    """Main time series plot - 3 months of all metrics."""

    fig, axes = plt.subplots(4, 1, figsize=(14, 10), sharex=True)
    fig.suptitle('Human Patterns: 90-Day State Trajectory', fontsize=14, fontweight='bold', y=0.98)

    metrics = [('energy', COLORS['energy']), ('mood', COLORS['mood']),
               ('stress', COLORS['stress']), ('focus', COLORS['focus'])]
    labels = ['Energy Level', 'Mood State', 'Stress Level', 'Focus Level']

    for ax, (metric, color), label in zip(axes, metrics, labels):
        # Raw data as subtle scatter
        ax.scatter(df['timestamp'], df[metric], alpha=0.15, s=8, color=color, zorder=1)

        # Daily average as line
        daily = df.groupby(df['timestamp'].dt.date)[metric].mean()
        dates = pd.to_datetime(daily.index)

        # Smoothed trend
        smoothed = gaussian_filter1d(daily.values, sigma=2)
        ax.plot(dates, smoothed, color=color, linewidth=2, label='7-day trend', zorder=3)
        ax.fill_between(dates, smoothed, alpha=0.15, color=color, zorder=2)

        # Styling
        ax.set_ylabel(label, fontsize=10)
        ax.set_ylim(-0.2, 3.2)
        ax.set_yticks([0, 1, 2, 3])
        ax.set_yticklabels(['0', '1', '2', '3'])
        ax.axhline(y=1.5, color=COLORS['grid'], linestyle='--', linewidth=0.8, alpha=0.5)
        ax.grid(True, alpha=0.3)

        # Add mean reference line
        mean_val = daily.mean()
        ax.axhline(y=mean_val, color=color, linestyle=':', linewidth=1, alpha=0.7)
        ax.text(dates[-1] + timedelta(days=1), mean_val, f'  {mean_val:.2f}',
                va='center', fontsize=8, color=color)

    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
    axes[-1].xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=0))
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")

def plot_correlation_matrix(df, save_path='chart_02_correlations.png'):
    """Correlation heatmap between all metrics."""

    fig, ax = plt.subplots(figsize=(8, 7))

    # Calculate correlations
    corr_cols = ['energy', 'mood', 'stress', 'focus', 'caffeine', 'exercised', 'outside']
    corr_matrix = df[corr_cols].corr()

    # Create heatmap
    im = ax.imshow(corr_matrix, cmap=DIVERGING_CMAP, vmin=-1, vmax=1, aspect='auto')

    # Add colorbar
    cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label('Correlation Coefficient', fontsize=10)

    # Labels
    labels = ['Energy', 'Mood', 'Stress', 'Focus', 'Caffeine', 'Exercise', 'Outside']
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=45, ha='right')
    ax.set_yticklabels(labels)

    # Add correlation values
    for i in range(len(labels)):
        for j in range(len(labels)):
            val = corr_matrix.iloc[i, j]
            color = 'white' if abs(val) > 0.5 else COLORS['text']
            ax.text(j, i, f'{val:.2f}', ha='center', va='center',
                   fontsize=9, color=color, fontweight='medium')

    ax.set_title('State-Behavior Correlation Matrix', fontsize=12, fontweight='bold', pad=15)

    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")

def plot_weekly_patterns(df, save_path='chart_03_weekly_patterns.png'):
    """Weekly rhythm analysis - heatmap style."""

    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    metrics = ['energy', 'mood', 'stress', 'focus']
    colors = [COLORS['energy'], COLORS['mood'], COLORS['stress'], COLORS['focus']]
    titles = ['Energy', 'Mood', 'Stress', 'Focus']

    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    periods = ['Morning', 'Afternoon', 'Evening']

    for ax, metric, color, title in zip(axes.flat, metrics, colors, titles):
        # Create pivot table
        pivot = df.pivot_table(values=metric, index='period', columns='day_of_week', aggfunc='mean')
        pivot = pivot.reindex(['morning', 'afternoon', 'evening'])
        pivot.columns = days
        pivot.index = periods

        # Heatmap
        cmap = LinearSegmentedColormap.from_list('custom', ['#F7F7F7', color])
        im = ax.imshow(pivot.values, cmap=cmap, aspect='auto', vmin=0, vmax=3)

        # Labels
        ax.set_xticks(range(7))
        ax.set_yticks(range(3))
        ax.set_xticklabels(days)
        ax.set_yticklabels(periods)

        # Values
        for i in range(3):
            for j in range(7):
                val = pivot.values[i, j]
                text_color = 'white' if val > 1.8 else COLORS['text']
                ax.text(j, i, f'{val:.1f}', ha='center', va='center',
                       fontsize=10, color=text_color, fontweight='medium')

        ax.set_title(f'{title} by Day & Time', fontsize=11, fontweight='bold')

    fig.suptitle('Weekly Rhythm Analysis', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")

def plot_distribution_analysis(df, save_path='chart_04_distributions.png'):
    """Distribution of states - violin/box hybrid."""

    fig, axes = plt.subplots(1, 4, figsize=(14, 5))

    metrics = ['energy', 'mood', 'stress', 'focus']
    colors = [COLORS['energy'], COLORS['mood'], COLORS['stress'], COLORS['focus']]
    titles = ['Energy', 'Mood', 'Stress', 'Focus']

    for ax, metric, color, title in zip(axes, metrics, colors, titles):
        data = df[metric]

        # Histogram
        counts, bins, patches = ax.hist(data, bins=[-0.5, 0.5, 1.5, 2.5, 3.5],
                                        color=color, alpha=0.7, edgecolor='white', linewidth=1.5)

        # Statistics
        mean_val = data.mean()
        std_val = data.std()

        ax.axvline(mean_val, color=COLORS['text'], linestyle='--', linewidth=2, label=f'Mean: {mean_val:.2f}')

        # Styling
        ax.set_xlabel('Value', fontsize=10)
        ax.set_ylabel('Frequency', fontsize=10)
        ax.set_title(f'{title}\n(n={len(data)}, SD={std_val:.2f})', fontsize=11, fontweight='bold')
        ax.set_xticks([0, 1, 2, 3])
        ax.legend(loc='upper right', fontsize=8)
        ax.grid(True, alpha=0.3, axis='y')

        # Add percentage labels
        total = len(data)
        for i, count in enumerate(counts):
            pct = count / total * 100
            ax.text(i, count + total*0.02, f'{pct:.1f}%', ha='center', fontsize=9, fontweight='medium')

    fig.suptitle('State Distribution Analysis (90 Days)', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")

def plot_state_space(df, save_path='chart_05_state_space.png'):
    """2D state-space visualization with density."""

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    pairs = [('energy', 'mood'), ('energy', 'focus'), ('mood', 'stress')]
    pair_colors = [(COLORS['energy'], COLORS['mood']),
                   (COLORS['energy'], COLORS['focus']),
                   (COLORS['mood'], COLORS['stress'])]

    for ax, (x_var, y_var), (c1, c2) in zip(axes, pairs, pair_colors):
        # Add jitter for visibility
        x = df[x_var] + np.random.normal(0, 0.08, len(df))
        y = df[y_var] + np.random.normal(0, 0.08, len(df))

        # 2D histogram for density
        h, xedges, yedges = np.histogram2d(df[x_var], df[y_var], bins=[4, 4], range=[[-0.5, 3.5], [-0.5, 3.5]])

        # Normalize and plot as background
        h_norm = h / h.max()
        extent = [-0.5, 3.5, -0.5, 3.5]
        ax.imshow(h_norm.T, origin='lower', extent=extent, cmap='Greys', alpha=0.3, aspect='auto')

        # Scatter with time coloring
        time_color = np.arange(len(df))
        scatter = ax.scatter(x, y, c=time_color, cmap='viridis', alpha=0.5, s=15, edgecolors='white', linewidth=0.3)

        # Grid lines at integer values
        for i in range(4):
            ax.axhline(i, color=COLORS['grid'], linewidth=0.5, alpha=0.5)
            ax.axvline(i, color=COLORS['grid'], linewidth=0.5, alpha=0.5)

        ax.set_xlim(-0.5, 3.5)
        ax.set_ylim(-0.5, 3.5)
        ax.set_xticks([0, 1, 2, 3])
        ax.set_yticks([0, 1, 2, 3])
        ax.set_xlabel(x_var.capitalize(), fontsize=10, color=c1, fontweight='bold')
        ax.set_ylabel(y_var.capitalize(), fontsize=10, color=c2, fontweight='bold')
        ax.set_title(f'{x_var.capitalize()} vs {y_var.capitalize()}', fontsize=11, fontweight='bold')
        ax.set_aspect('equal')

        # Correlation annotation
        corr = df[x_var].corr(df[y_var])
        ax.text(0.05, 0.95, f'r = {corr:.3f}', transform=ax.transAxes,
               fontsize=10, verticalalignment='top', fontweight='medium',
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

    # Add colorbar for time
    cbar = plt.colorbar(scatter, ax=axes[-1], fraction=0.046, pad=0.04)
    cbar.set_label('Time (Entry #)', fontsize=9)

    fig.suptitle('State-Space Trajectories', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")

def plot_calendar_heatmap(df, save_path='chart_06_calendar_heatmap.png'):
    """GitHub-style calendar heatmap for each metric."""

    fig, axes = plt.subplots(4, 1, figsize=(14, 8))

    metrics = ['energy', 'mood', 'stress', 'focus']
    colors = [COLORS['energy'], COLORS['mood'], COLORS['stress'], COLORS['focus']]

    # Get daily averages
    daily = df.groupby(df['timestamp'].dt.date).agg({m: 'mean' for m in metrics})

    for ax, metric, color in zip(axes, metrics, colors):
        dates = pd.to_datetime(daily.index)
        values = daily[metric].values

        # Calculate weeks and days
        start_date = dates.min()
        weeks = [(d - start_date).days // 7 for d in dates]
        day_of_week = [d.weekday() for d in dates]

        # Create heatmap data
        max_week = max(weeks) + 1
        heatmap = np.full((7, max_week), np.nan)

        for i, (w, d, v) in enumerate(zip(weeks, day_of_week, values)):
            heatmap[d, w] = v

        # Custom colormap
        cmap = LinearSegmentedColormap.from_list('custom', ['#EEEEEE', color])

        im = ax.imshow(heatmap, cmap=cmap, aspect='auto', vmin=0, vmax=3)

        ax.set_yticks(range(7))
        ax.set_yticklabels(['M', 'T', 'W', 'T', 'F', 'S', 'S'], fontsize=8)
        ax.set_ylabel(metric.capitalize(), fontsize=10, fontweight='bold')

        # Week labels
        week_labels = [(start_date + timedelta(weeks=w)).strftime('%b %d') for w in range(0, max_week, 2)]
        ax.set_xticks(range(0, max_week, 2))
        ax.set_xticklabels(week_labels, fontsize=8, rotation=45, ha='right')

        ax.tick_params(length=0)

        # Remove spines
        for spine in ax.spines.values():
            spine.set_visible(False)

    # Colorbar
    cbar = plt.colorbar(im, ax=axes, fraction=0.01, pad=0.02)
    cbar.set_label('Daily Average', fontsize=9)

    fig.suptitle('90-Day Calendar View', fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")

def plot_fractal_patterns(df, save_path='chart_07_fractal_patterns.png'):
    """Multi-scale pattern analysis - the fractal view."""

    fig = plt.figure(figsize=(14, 10))
    gs = GridSpec(3, 2, figure=fig, height_ratios=[1, 1, 1.2])

    # Get energy data for demonstration
    metric = 'energy'
    color = COLORS['energy']

    # Daily level
    ax1 = fig.add_subplot(gs[0, 0])
    daily = df.groupby(df['timestamp'].dt.date)[metric].mean()
    daily.index = pd.to_datetime(daily.index)
    dates = daily.index
    ax1.plot(dates, daily.values, color=color, linewidth=1.5, alpha=0.7)
    ax1.fill_between(dates, daily.values, alpha=0.2, color=color)
    ax1.set_title('Daily Scale (90 days)', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Energy', fontsize=10)
    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
    ax1.set_ylim(0, 3)
    ax1.grid(True, alpha=0.3)

    # Weekly level
    ax2 = fig.add_subplot(gs[0, 1])
    weekly = daily.resample('W').mean()
    ax2.plot(weekly.index, weekly.values, color=color, linewidth=2, marker='o', markersize=4)
    ax2.fill_between(weekly.index, weekly.values, alpha=0.2, color=color)
    ax2.set_title('Weekly Scale (13 weeks)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Energy', fontsize=10)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
    ax2.set_ylim(0, 3)
    ax2.grid(True, alpha=0.3)

    # Hour of day pattern
    ax3 = fig.add_subplot(gs[1, 0])
    hourly = df.groupby('hour')[metric].agg(['mean', 'std'])
    ax3.plot(hourly.index, hourly['mean'], color=color, linewidth=2, marker='o', markersize=6)
    ax3.fill_between(hourly.index, hourly['mean'] - hourly['std'], hourly['mean'] + hourly['std'], alpha=0.2, color=color)
    ax3.set_title('Circadian Pattern (Hour of Day)', fontsize=11, fontweight='bold')
    ax3.set_xlabel('Hour', fontsize=10)
    ax3.set_ylabel('Energy', fontsize=10)
    ax3.set_xticks([8, 14, 20])
    ax3.set_xticklabels(['8 AM', '2 PM', '8 PM'])
    ax3.set_ylim(0, 3)
    ax3.grid(True, alpha=0.3)

    # Day of week pattern
    ax4 = fig.add_subplot(gs[1, 1])
    dow = df.groupby('day_of_week')[metric].agg(['mean', 'std'])
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    ax4.bar(range(7), dow['mean'], yerr=dow['std'], color=color, alpha=0.7, capsize=3, error_kw={'linewidth': 1})
    ax4.set_title('Weekly Pattern (Day of Week)', fontsize=11, fontweight='bold')
    ax4.set_xlabel('Day', fontsize=10)
    ax4.set_ylabel('Energy', fontsize=10)
    ax4.set_xticks(range(7))
    ax4.set_xticklabels(days)
    ax4.set_ylim(0, 3)
    ax4.grid(True, alpha=0.3, axis='y')

    # Autocorrelation
    ax5 = fig.add_subplot(gs[2, :])
    from pandas.plotting import autocorrelation_plot

    # Manual autocorrelation calculation
    series = daily.values
    n = len(series)
    mean = np.mean(series)
    var = np.var(series)

    lags = range(1, min(30, n//2))
    autocorr = []
    for lag in lags:
        c = np.sum((series[:-lag] - mean) * (series[lag:] - mean)) / (n * var)
        autocorr.append(c)

    ax5.bar(lags, autocorr, color=color, alpha=0.7, width=0.8)
    ax5.axhline(0, color=COLORS['text'], linewidth=0.5)
    ax5.axhline(1.96/np.sqrt(n), color=COLORS['accent'], linestyle='--', linewidth=1, label='95% CI')
    ax5.axhline(-1.96/np.sqrt(n), color=COLORS['accent'], linestyle='--', linewidth=1)
    ax5.set_title('Autocorrelation Function (Daily Energy)', fontsize=11, fontweight='bold')
    ax5.set_xlabel('Lag (Days)', fontsize=10)
    ax5.set_ylabel('Autocorrelation', fontsize=10)
    ax5.legend(loc='upper right', fontsize=8)
    ax5.set_xlim(0, 30)
    ax5.grid(True, alpha=0.3)

    fig.suptitle('Fractal Time Pattern Analysis: Energy', fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")

def plot_behavioral_impact(df, save_path='chart_08_behavioral_impact.png'):
    """Behavioral input vs state output analysis."""

    fig, axes = plt.subplots(2, 3, figsize=(14, 8))

    behaviors = ['caffeine', 'exercised', 'outside']
    states = ['energy', 'mood']

    for i, state in enumerate(states):
        for j, behavior in enumerate(behaviors):
            ax = axes[i, j]

            # Split by behavior
            with_behavior = df[df[behavior] == 1][state]
            without_behavior = df[df[behavior] == 0][state]

            # Box plot style comparison
            positions = [0, 1]
            bp = ax.boxplot([without_behavior, with_behavior], positions=positions, widths=0.6,
                           patch_artist=True, showfliers=False)

            colors_box = [COLORS['grid'], COLORS[state]]
            for patch, color in zip(bp['boxes'], colors_box):
                patch.set_facecolor(color)
                patch.set_alpha(0.7)

            for median in bp['medians']:
                median.set_color(COLORS['text'])
                median.set_linewidth(2)

            # Add individual points with jitter
            for pos, data in zip(positions, [without_behavior, with_behavior]):
                jitter = np.random.normal(0, 0.05, len(data))
                ax.scatter([pos] * len(data) + jitter, data, alpha=0.1, s=10, color=COLORS['text'])

            # Stats
            mean_diff = with_behavior.mean() - without_behavior.mean()
            t_stat, p_val = stats.ttest_ind(with_behavior, without_behavior)

            sig = '***' if p_val < 0.001 else '**' if p_val < 0.01 else '*' if p_val < 0.05 else ''

            ax.set_xticks([0, 1])
            ax.set_xticklabels([f'No {behavior.capitalize()}', f'{behavior.capitalize()}'])
            ax.set_ylabel(state.capitalize() if j == 0 else '', fontsize=10)
            ax.set_title(f'{behavior.capitalize()} → {state.capitalize()}\n(Δ={mean_diff:+.2f}{sig})',
                        fontsize=10, fontweight='bold')
            ax.set_ylim(-0.3, 3.3)
            ax.grid(True, alpha=0.3, axis='y')

    fig.suptitle('Behavioral Input Impact Analysis', fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")

def plot_rolling_statistics(df, save_path='chart_09_rolling_stats.png'):
    """Rolling mean and volatility analysis."""

    fig, axes = plt.subplots(2, 1, figsize=(14, 8), sharex=True)

    # Get daily averages
    daily = df.groupby(df['timestamp'].dt.date).agg({
        'energy': 'mean', 'mood': 'mean', 'stress': 'mean', 'focus': 'mean'
    })
    daily.index = pd.to_datetime(daily.index)

    metrics = ['energy', 'mood', 'stress', 'focus']
    colors_list = [COLORS['energy'], COLORS['mood'], COLORS['stress'], COLORS['focus']]

    # Rolling mean (7-day)
    ax1 = axes[0]
    for metric, color in zip(metrics, colors_list):
        rolling_mean = daily[metric].rolling(7, center=True).mean()
        ax1.plot(daily.index, rolling_mean, color=color, linewidth=2, label=metric.capitalize())

    ax1.set_ylabel('7-Day Rolling Mean', fontsize=10)
    ax1.set_title('Smoothed State Trends', fontsize=12, fontweight='bold')
    ax1.legend(loc='upper right', ncol=4, fontsize=9)
    ax1.set_ylim(0, 3)
    ax1.grid(True, alpha=0.3)
    ax1.axhline(1.5, color=COLORS['grid'], linestyle='--', linewidth=1, alpha=0.5)

    # Rolling volatility (7-day standard deviation)
    ax2 = axes[1]
    for metric, color in zip(metrics, colors_list):
        rolling_std = daily[metric].rolling(7, center=True).std()
        ax2.plot(daily.index, rolling_std, color=color, linewidth=2, label=metric.capitalize())

    ax2.set_ylabel('7-Day Rolling SD', fontsize=10)
    ax2.set_xlabel('Date', fontsize=10)
    ax2.set_title('State Volatility (Stability Analysis)', fontsize=12, fontweight='bold')
    ax2.legend(loc='upper right', ncol=4, fontsize=9)
    ax2.set_ylim(0, 1.5)
    ax2.grid(True, alpha=0.3)

    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
    ax2.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=0))
    plt.xticks(rotation=45)

    fig.suptitle('Rolling Statistics Analysis', fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")

def plot_composite_score(df, save_path='chart_10_composite_wellbeing.png'):
    """Composite wellbeing score over time."""

    fig, axes = plt.subplots(2, 1, figsize=(14, 8), sharex=True,
                             gridspec_kw={'height_ratios': [2, 1]})

    # Calculate composite score: (energy + mood + focus + (3 - stress)) / 4
    # Inverted stress so high = good
    df['wellbeing'] = (df['energy'] + df['mood'] + df['focus'] + (3 - df['stress'])) / 4

    daily = df.groupby(df['timestamp'].dt.date)['wellbeing'].mean()
    daily.index = pd.to_datetime(daily.index)

    # Main composite score
    ax1 = axes[0]

    # Background zones
    ax1.axhspan(0, 1, color='#FFCDD2', alpha=0.3, label='Low')
    ax1.axhspan(1, 2, color='#FFF9C4', alpha=0.3, label='Moderate')
    ax1.axhspan(2, 3, color='#C8E6C9', alpha=0.3, label='High')

    # Raw daily values
    ax1.scatter(daily.index, daily.values, alpha=0.4, s=25, color=COLORS['accent'], zorder=2)

    # Smoothed trend
    smoothed = gaussian_filter1d(daily.values, sigma=3)
    ax1.plot(daily.index, smoothed, color=COLORS['positive'], linewidth=3, zorder=3, label='Trend')

    # Confidence band
    rolling_std = daily.rolling(7, center=True).std()
    ax1.fill_between(daily.index, smoothed - rolling_std, smoothed + rolling_std,
                     alpha=0.2, color=COLORS['positive'])

    ax1.set_ylabel('Composite Wellbeing Score', fontsize=11)
    ax1.set_title('Overall Wellbeing Index', fontsize=12, fontweight='bold')
    ax1.set_ylim(0, 3)
    ax1.legend(loc='upper right', fontsize=9)
    ax1.grid(True, alpha=0.3)

    # Weekly change indicator
    ax2 = axes[1]
    weekly = daily.resample('W').mean()
    weekly_change = weekly.diff()

    colors = [COLORS['positive'] if x > 0 else COLORS['negative'] for x in weekly_change.values]
    ax2.bar(weekly.index[1:], weekly_change.values[1:], width=5, color=colors[1:], alpha=0.7)
    ax2.axhline(0, color=COLORS['text'], linewidth=1)
    ax2.set_ylabel('Weekly Change', fontsize=10)
    ax2.set_xlabel('Date', fontsize=10)
    ax2.grid(True, alpha=0.3, axis='y')

    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
    plt.xticks(rotation=45)

    fig.suptitle('Composite Wellbeing Analysis', fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == '__main__':
    print("=" * 60)
    print("HUMAN PATTERNS - Scientific Visualization Suite")
    print("=" * 60)
    print()

    # Generate 3 months of data
    start_date = datetime(2024, 9, 6)  # 3 months ago
    print(f"Generating 90 days of data starting {start_date.strftime('%Y-%m-%d')}...")
    df = generate_realistic_data(start_date, days=90, entries_per_day=3)
    print(f"Generated {len(df)} entries")
    print()

    # Save data
    csv_path = 'human_patterns_mock_data.csv'
    df.to_csv(csv_path, index=False)
    print(f"Data saved to: {csv_path}")
    print()

    # Generate all charts
    print("Generating visualizations...")
    print("-" * 40)

    plot_timeseries_overview(df)
    plot_correlation_matrix(df)
    plot_weekly_patterns(df)
    plot_distribution_analysis(df)
    plot_state_space(df)
    plot_calendar_heatmap(df)
    plot_fractal_patterns(df)
    plot_behavioral_impact(df)
    plot_rolling_statistics(df)
    plot_composite_score(df)

    print()
    print("=" * 60)
    print("All visualizations generated successfully!")
    print("=" * 60)
