"""
Human Patterns - Cross-Scale Pattern Visualization
Shows patterns echoing and intertwining across time scales
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.gridspec import GridSpec
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import ConnectionPatch
from scipy.ndimage import gaussian_filter1d
from scipy import signal
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# ============================================================================
# STYLE
# ============================================================================
COLORS = {
    'hour': '#1A535C',
    'day': '#4ECDC4',
    'week': '#FF6B6B',
    'month': '#FFE66D',
    'energy': '#2E86AB',
    'mood': '#A23B72',
    'stress': '#F18F01',
    'focus': '#C73E1D',
    'bg': '#FAFAFA',
    'grid': '#E0E0E0',
    'text': '#1A1A1A',
    'connector': '#888888',
}

plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 10,
    'axes.titlesize': 11,
    'axes.titleweight': 'bold',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.facecolor': COLORS['bg'],
    'axes.facecolor': COLORS['bg'],
})

# ============================================================================
# LOAD DATA
# ============================================================================

def load_data():
    """Load the mock data generated earlier."""
    df = pd.read_csv('human_patterns_mock_data.csv', parse_dates=['timestamp'])
    return df

# ============================================================================
# CROSS-SCALE VISUALIZATIONS
# ============================================================================

def plot_nested_scales(df, save_path='chart_11_nested_scales.png'):
    """
    Nested time scales showing how patterns contain each other.
    Like Russian dolls - monthly contains weekly contains daily contains hourly.
    """

    fig = plt.figure(figsize=(16, 12))

    # Create nested structure
    gs = GridSpec(4, 4, figure=fig, height_ratios=[1, 1, 1, 1.5],
                  hspace=0.3, wspace=0.3)

    metric = 'energy'
    color = COLORS['energy']

    # === TOP ROW: Full 90-day view ===
    ax_full = fig.add_subplot(gs[0, :])
    daily = df.groupby(df['timestamp'].dt.date)[metric].mean()
    daily.index = pd.to_datetime(daily.index)
    smoothed = gaussian_filter1d(daily.values, sigma=2)
    ax_full.fill_between(daily.index, smoothed, alpha=0.3, color=color)
    ax_full.plot(daily.index, smoothed, color=color, linewidth=2)
    ax_full.set_title('90-DAY OVERVIEW', fontsize=12, fontweight='bold', loc='left')
    ax_full.set_ylabel('Energy')
    ax_full.set_ylim(0, 3)
    ax_full.axhline(1.5, color=COLORS['grid'], linestyle='--', alpha=0.5)

    # Highlight a month
    month_start = daily.index[30]
    month_end = daily.index[60]
    ax_full.axvspan(month_start, month_end, alpha=0.15, color=COLORS['month'])
    ax_full.annotate('', xy=(month_start, 0.1), xytext=(month_end, 0.1),
                     arrowprops=dict(arrowstyle='<->', color=COLORS['month'], lw=2))

    # === SECOND ROW: Month view ===
    ax_month = fig.add_subplot(gs[1, :])
    month_data = daily.loc[month_start:month_end]
    ax_month.fill_between(month_data.index, month_data.values, alpha=0.3, color=color)
    ax_month.plot(month_data.index, month_data.values, color=color, linewidth=2, marker='o', markersize=4)
    ax_month.set_title('30-DAY ZOOM (Month)', fontsize=12, fontweight='bold', loc='left')
    ax_month.set_ylabel('Energy')
    ax_month.set_ylim(0, 3)
    ax_month.axhline(1.5, color=COLORS['grid'], linestyle='--', alpha=0.5)

    # Highlight a week
    week_start = month_data.index[7]
    week_end = month_data.index[14]
    ax_month.axvspan(week_start, week_end, alpha=0.15, color=COLORS['week'])

    # === THIRD ROW: Week view ===
    ax_week = fig.add_subplot(gs[2, :])
    week_mask = (df['timestamp'] >= week_start) & (df['timestamp'] < week_end)
    week_df = df[week_mask]

    ax_week.scatter(week_df['timestamp'], week_df[metric], alpha=0.5, s=50, color=color, zorder=2)
    # Connect with line
    ax_week.plot(week_df['timestamp'], week_df[metric], color=color, linewidth=1, alpha=0.5, zorder=1)

    ax_week.set_title('7-DAY ZOOM (Week)', fontsize=12, fontweight='bold', loc='left')
    ax_week.set_ylabel('Energy')
    ax_week.set_ylim(-0.2, 3.2)
    ax_week.set_yticks([0, 1, 2, 3])
    ax_week.axhline(1.5, color=COLORS['grid'], linestyle='--', alpha=0.5)

    # Highlight a day
    day_target = week_start + timedelta(days=3)
    ax_week.axvspan(day_target, day_target + timedelta(days=1), alpha=0.15, color=COLORS['day'])

    # === BOTTOM ROW: Day view with hourly pattern overlay ===
    ax_day = fig.add_subplot(gs[3, :2])
    day_mask = (df['timestamp'].dt.date == day_target.date())
    day_df = df[day_mask]

    # Plot the day's entries
    for idx, row in day_df.iterrows():
        ax_day.scatter(row['timestamp'].hour, row[metric], s=150, color=color, zorder=3, edgecolor='white', linewidth=2)
        ax_day.annotate(f"{row[metric]}", (row['timestamp'].hour, row[metric] + 0.15),
                       ha='center', fontsize=10, fontweight='bold')

    # Show typical pattern as background
    hourly_avg = df.groupby('hour')[metric].mean()
    ax_day.bar(hourly_avg.index, hourly_avg.values, alpha=0.2, color=COLORS['grid'], width=0.8)
    ax_day.plot(hourly_avg.index, hourly_avg.values, color=COLORS['grid'], linestyle='--', linewidth=2, label='Typical Pattern')

    ax_day.set_title(f'SINGLE DAY ({day_target.strftime("%b %d")})', fontsize=12, fontweight='bold', loc='left')
    ax_day.set_xlabel('Hour of Day')
    ax_day.set_ylabel('Energy')
    ax_day.set_xlim(6, 22)
    ax_day.set_ylim(-0.2, 3.5)
    ax_day.set_xticks([8, 12, 16, 20])
    ax_day.set_xticklabels(['8 AM', '12 PM', '4 PM', '8 PM'])
    ax_day.legend(loc='upper right', fontsize=9)

    # === BOTTOM RIGHT: Pattern comparison ===
    ax_compare = fig.add_subplot(gs[3, 2:])

    # Normalize and overlay patterns from different scales
    def normalize(arr):
        arr = np.array(arr)
        return (arr - arr.min()) / (arr.max() - arr.min() + 1e-8)

    # Hourly pattern
    hourly_norm = normalize(hourly_avg.values)
    x_hourly = np.linspace(0, 1, len(hourly_norm))

    # Weekly pattern (day of week)
    dow_avg = df.groupby('day_of_week')[metric].mean().values
    dow_norm = normalize(dow_avg)
    x_dow = np.linspace(0, 1, len(dow_norm))

    # Monthly pattern (week of month approximation)
    df['week_of_data'] = (df['timestamp'] - df['timestamp'].min()).dt.days // 7
    weekly_avg = df.groupby('week_of_data')[metric].mean().values[:4]  # First 4 weeks
    weekly_norm = normalize(weekly_avg)
    x_weekly = np.linspace(0, 1, len(weekly_norm))

    ax_compare.plot(x_hourly, hourly_norm, color=COLORS['hour'], linewidth=3, label='Hourly (within day)', marker='o')
    ax_compare.plot(x_dow, dow_norm, color=COLORS['week'], linewidth=3, label='Daily (within week)', marker='s')
    ax_compare.plot(x_weekly, weekly_norm, color=COLORS['month'], linewidth=3, label='Weekly (within month)', marker='^')

    ax_compare.set_title('PATTERN SHAPE COMPARISON (Normalized)', fontsize=12, fontweight='bold', loc='left')
    ax_compare.set_xlabel('Relative Position in Cycle (0→1)')
    ax_compare.set_ylabel('Normalized Energy')
    ax_compare.legend(loc='lower right', fontsize=9)
    ax_compare.set_xlim(0, 1)
    ax_compare.set_ylim(-0.1, 1.1)
    ax_compare.grid(True, alpha=0.3)

    fig.suptitle('NESTED TIME SCALES: Energy Patterns Across Temporal Resolution',
                 fontsize=14, fontweight='bold', y=0.98)

    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


def plot_scale_correlation_matrix(df, save_path='chart_12_scale_correlations.png'):
    """
    Correlation between patterns at different scales.
    Does your hourly pattern predict your weekly pattern?
    """

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    metrics = ['energy', 'mood', 'stress']
    colors = [COLORS['energy'], COLORS['mood'], COLORS['stress']]

    for ax, metric, color in zip(axes, metrics, colors):
        # Extract patterns at each scale
        hourly = df.groupby('hour')[metric].mean().values
        daily_dow = df.groupby('day_of_week')[metric].mean().values

        # Morning vs afternoon energy
        morning = df[df['hour'] == 8][metric].values
        afternoon = df[df['hour'] == 14][metric].values
        evening = df[df['hour'] == 20][metric].values

        # Weekend vs weekday
        weekend = df[df['day_of_week'] >= 5][metric].values
        weekday = df[df['day_of_week'] < 5][metric].values

        # Create comparison data
        labels = ['Morning\nvs\nAfternoon', 'Afternoon\nvs\nEvening', 'Weekday\nvs\nWeekend',
                  'Mon\nvs\nFri', 'Week 1\nvs\nWeek 4']

        # Calculate correlations/differences
        comparisons = [
            np.corrcoef(morning[:len(afternoon)], afternoon[:len(morning)])[0, 1],
            np.corrcoef(afternoon[:len(evening)], evening[:len(afternoon)])[0, 1],
            np.mean(weekday) - np.mean(weekend),  # Difference
            df[df['day_of_week'] == 0][metric].mean() - df[df['day_of_week'] == 4][metric].mean(),
            df[df['week_of_data'] == 0][metric].mean() - df[df['week_of_data'] == 3][metric].mean()
        ]

        bars = ax.bar(range(5), comparisons, color=color, alpha=0.7, edgecolor='white', linewidth=2)

        # Color bars by sign
        for bar, val in zip(bars, comparisons):
            if val < 0:
                bar.set_alpha(0.4)

        ax.axhline(0, color=COLORS['text'], linewidth=1)
        ax.set_xticks(range(5))
        ax.set_xticklabels(labels, fontsize=8)
        ax.set_ylabel('Correlation / Difference')
        ax.set_title(f'{metric.capitalize()}', fontsize=12, fontweight='bold')
        ax.set_ylim(-1, 1)
        ax.grid(True, alpha=0.3, axis='y')

        # Add value labels
        for i, v in enumerate(comparisons):
            ax.text(i, v + 0.05 if v >= 0 else v - 0.1, f'{v:.2f}',
                   ha='center', fontsize=9, fontweight='bold')

    fig.suptitle('Cross-Scale Pattern Relationships', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


def plot_wavelet_decomposition(df, save_path='chart_13_wavelet_scales.png'):
    """
    Wavelet-style decomposition showing energy at different time scales.
    """

    fig, axes = plt.subplots(5, 1, figsize=(14, 12), sharex=True)

    metric = 'energy'
    color = COLORS['energy']

    # Get daily data
    daily = df.groupby(df['timestamp'].dt.date)[metric].mean()
    daily.index = pd.to_datetime(daily.index)
    x = daily.values
    dates = daily.index

    # Original signal
    ax = axes[0]
    ax.plot(dates, x, color=color, linewidth=1.5)
    ax.fill_between(dates, x, alpha=0.2, color=color)
    ax.set_ylabel('Raw Signal')
    ax.set_title('MULTI-SCALE DECOMPOSITION: Energy', fontsize=12, fontweight='bold', loc='left')
    ax.set_ylim(0, 3)
    ax.axhline(np.mean(x), color=COLORS['grid'], linestyle='--', alpha=0.7)
    ax.text(dates[-1], np.mean(x), f'  μ={np.mean(x):.2f}', va='center', fontsize=9)

    # Different smoothing scales
    scales = [
        (3, 'High Frequency (3-day)', '#E63946'),
        (7, 'Weekly Cycle (7-day)', '#F4A261'),
        (14, 'Bi-weekly (14-day)', '#2A9D8F'),
        (30, 'Monthly Trend (30-day)', '#264653'),
    ]

    prev_smoothed = x

    for i, (window, label, scale_color) in enumerate(scales, 1):
        ax = axes[i]

        # Smooth at this scale
        if window < len(x):
            smoothed = gaussian_filter1d(x, sigma=window/3)

            # Extract this frequency band (difference from smoother version)
            if i < 4:
                next_window = scales[i][0] if i < len(scales) else window * 2
                next_smoothed = gaussian_filter1d(x, sigma=next_window/3)
                band = smoothed - next_smoothed
            else:
                band = smoothed - np.mean(x)

            ax.fill_between(dates, band, alpha=0.4, color=scale_color)
            ax.plot(dates, band, color=scale_color, linewidth=1.5)
            ax.axhline(0, color=COLORS['grid'], linewidth=1)

            # Add power annotation
            power = np.std(band)
            ax.text(0.02, 0.85, f'σ = {power:.3f}', transform=ax.transAxes,
                   fontsize=10, fontweight='bold', color=scale_color)

        ax.set_ylabel(label, fontsize=9)
        ax.set_ylim(-0.8, 0.8)

    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
    axes[-1].set_xlabel('Date')

    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


def plot_phase_space_trajectory(df, save_path='chart_14_phase_space.png'):
    """
    Phase space plot showing system dynamics across scales.
    """

    fig = plt.figure(figsize=(14, 10))
    gs = GridSpec(2, 3, figure=fig, hspace=0.3, wspace=0.3)

    # Get daily data
    daily = df.groupby(df['timestamp'].dt.date).agg({
        'energy': 'mean', 'mood': 'mean', 'stress': 'mean', 'focus': 'mean'
    })
    daily.index = pd.to_datetime(daily.index)

    # === Main phase space: Energy vs Mood trajectory ===
    ax_main = fig.add_subplot(gs[0, :2])

    energy = daily['energy'].values
    mood = daily['mood'].values
    days = np.arange(len(energy))

    # Create color gradient for time
    colors = plt.cm.viridis(days / len(days))

    # Plot trajectory
    for i in range(len(energy) - 1):
        ax_main.plot(energy[i:i+2], mood[i:i+2], color=colors[i], linewidth=2, alpha=0.7)

    # Mark start and end
    ax_main.scatter(energy[0], mood[0], s=200, c='green', marker='o', zorder=5, label='Start', edgecolor='white', linewidth=2)
    ax_main.scatter(energy[-1], mood[-1], s=200, c='red', marker='s', zorder=5, label='End', edgecolor='white', linewidth=2)

    # Add density contours
    from scipy.stats import gaussian_kde
    xy = np.vstack([energy, mood])
    try:
        kde = gaussian_kde(xy)
        xgrid = np.linspace(0, 3, 50)
        ygrid = np.linspace(0, 3, 50)
        Xgrid, Ygrid = np.meshgrid(xgrid, ygrid)
        Z = kde(np.vstack([Xgrid.ravel(), Ygrid.ravel()])).reshape(Xgrid.shape)
        ax_main.contour(Xgrid, Ygrid, Z, levels=5, colors=COLORS['grid'], alpha=0.5, linewidths=1)
    except:
        pass

    ax_main.set_xlabel('Energy', fontsize=11)
    ax_main.set_ylabel('Mood', fontsize=11)
    ax_main.set_title('Phase Space Trajectory (90 Days)', fontsize=12, fontweight='bold')
    ax_main.set_xlim(-0.1, 3.1)
    ax_main.set_ylim(-0.1, 3.1)
    ax_main.legend(loc='lower right')
    ax_main.grid(True, alpha=0.3)

    # Add colorbar for time
    sm = plt.cm.ScalarMappable(cmap='viridis', norm=plt.Normalize(0, 90))
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax_main, fraction=0.046, pad=0.04)
    cbar.set_label('Day', fontsize=10)

    # === Velocity plot (rate of change) ===
    ax_vel = fig.add_subplot(gs[0, 2])

    d_energy = np.diff(energy)
    d_mood = np.diff(mood)

    ax_vel.scatter(d_energy, d_mood, c=days[:-1], cmap='viridis', alpha=0.6, s=30)
    ax_vel.axhline(0, color=COLORS['grid'], linewidth=1)
    ax_vel.axvline(0, color=COLORS['grid'], linewidth=1)

    # Quadrant labels
    ax_vel.text(0.5, 0.5, 'Improving', transform=ax_vel.transAxes, ha='center', fontsize=9, alpha=0.5)
    ax_vel.text(0.5, 0.1, 'Energy↓', transform=ax_vel.transAxes, ha='center', fontsize=9, alpha=0.5)

    ax_vel.set_xlabel('ΔEnergy/day', fontsize=10)
    ax_vel.set_ylabel('ΔMood/day', fontsize=10)
    ax_vel.set_title('Rate of Change', fontsize=11, fontweight='bold')
    ax_vel.set_xlim(-1.5, 1.5)
    ax_vel.set_ylim(-1.5, 1.5)

    # === Weekly orbits ===
    ax_orbit = fig.add_subplot(gs[1, 0])

    # Average trajectory through the week
    dow_energy = df.groupby('day_of_week')['energy'].mean()
    dow_mood = df.groupby('day_of_week')['mood'].mean()

    days_labels = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    week_colors = plt.cm.coolwarm(np.linspace(0, 1, 7))

    for i in range(7):
        next_i = (i + 1) % 7
        ax_orbit.annotate('', xy=(dow_energy.iloc[next_i], dow_mood.iloc[next_i]),
                         xytext=(dow_energy.iloc[i], dow_mood.iloc[i]),
                         arrowprops=dict(arrowstyle='->', color=week_colors[i], lw=2))
        ax_orbit.scatter(dow_energy.iloc[i], dow_mood.iloc[i], s=100, c=[week_colors[i]],
                        zorder=3, edgecolor='white', linewidth=2)
        ax_orbit.annotate(days_labels[i], (dow_energy.iloc[i], dow_mood.iloc[i]),
                         xytext=(5, 5), textcoords='offset points', fontsize=9)

    ax_orbit.set_xlabel('Energy', fontsize=10)
    ax_orbit.set_ylabel('Mood', fontsize=10)
    ax_orbit.set_title('Weekly Orbit (Average)', fontsize=11, fontweight='bold')
    ax_orbit.set_xlim(1, 2.5)
    ax_orbit.set_ylim(1, 2.5)
    ax_orbit.grid(True, alpha=0.3)

    # === Daily orbits ===
    ax_daily = fig.add_subplot(gs[1, 1])

    hour_energy = df.groupby('hour')['energy'].mean()
    hour_mood = df.groupby('hour')['mood'].mean()

    hours = hour_energy.index.tolist()
    hour_labels = ['8AM', '2PM', '8PM']
    time_colors = ['#2E86AB', '#F18F01', '#A23B72']

    for i, (h, label, c) in enumerate(zip(hours, hour_labels, time_colors)):
        ax_daily.scatter(hour_energy.loc[h], hour_mood.loc[h], s=200, c=c,
                        zorder=3, edgecolor='white', linewidth=2, label=label)

    # Connect in order
    for i in range(len(hours) - 1):
        ax_daily.annotate('', xy=(hour_energy.iloc[i+1], hour_mood.iloc[i+1]),
                         xytext=(hour_energy.iloc[i], hour_mood.iloc[i]),
                         arrowprops=dict(arrowstyle='->', color=COLORS['grid'], lw=2))

    ax_daily.set_xlabel('Energy', fontsize=10)
    ax_daily.set_ylabel('Mood', fontsize=10)
    ax_daily.set_title('Daily Orbit (Average)', fontsize=11, fontweight='bold')
    ax_daily.legend(loc='lower right', fontsize=9)
    ax_daily.set_xlim(1, 2.5)
    ax_daily.set_ylim(1.5, 2.5)
    ax_daily.grid(True, alpha=0.3)

    # === Attractor analysis ===
    ax_attractor = fig.add_subplot(gs[1, 2])

    # Find most common states (attractors)
    from collections import Counter

    states = list(zip(np.round(energy).astype(int), np.round(mood).astype(int)))
    state_counts = Counter(states)

    for (e, m), count in state_counts.items():
        size = count * 50
        ax_attractor.scatter(e, m, s=size, c=COLORS['energy'], alpha=0.5, edgecolor='white', linewidth=1)
        if count > 3:
            ax_attractor.annotate(f'{count}', (e, m), ha='center', va='center', fontsize=9, fontweight='bold')

    ax_attractor.set_xlabel('Energy (rounded)', fontsize=10)
    ax_attractor.set_ylabel('Mood (rounded)', fontsize=10)
    ax_attractor.set_title('State Attractors (Visit Frequency)', fontsize=11, fontweight='bold')
    ax_attractor.set_xlim(-0.5, 3.5)
    ax_attractor.set_ylim(-0.5, 3.5)
    ax_attractor.set_xticks([0, 1, 2, 3])
    ax_attractor.set_yticks([0, 1, 2, 3])
    ax_attractor.grid(True, alpha=0.3)

    fig.suptitle('PHASE SPACE ANALYSIS: System Dynamics Across Time Scales',
                 fontsize=14, fontweight='bold', y=0.98)

    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


def plot_biometric_correlation_mockup(save_path='chart_15_biometric_integration.png'):
    """
    Mock visualization of how HealthKit data would intertwine with subjective data.
    """

    np.random.seed(42)

    fig = plt.figure(figsize=(14, 12))
    gs = GridSpec(3, 2, figure=fig, hspace=0.35, wspace=0.25)

    # Generate mock biometric data
    n_days = 90
    dates = pd.date_range(start='2024-09-06', periods=n_days, freq='D')

    # Mock data with correlations
    steps = 5000 + 3000 * np.random.random(n_days) + 1000 * np.sin(2 * np.pi * np.arange(n_days) / 7)
    heart_rate = 65 + 10 * np.random.random(n_days)
    hrv = 40 + 20 * np.random.random(n_days) - 0.002 * steps  # HRV inversely related to activity
    sleep = 6 + 2 * np.random.random(n_days)

    # Subjective energy correlated with sleep and steps
    energy = 0.3 * (sleep - 6) + 0.0002 * (steps - 5000) + np.random.normal(0, 0.3, n_days)
    energy = np.clip(energy + 1.5, 0, 3)

    # Stress inversely correlated with HRV
    stress = 3 - 0.05 * (hrv - 40) + np.random.normal(0, 0.4, n_days)
    stress = np.clip(stress, 0, 3)

    # === Steps vs Energy ===
    ax1 = fig.add_subplot(gs[0, 0])
    sc = ax1.scatter(steps, energy, c=np.arange(n_days), cmap='viridis', alpha=0.6, s=40)
    z = np.polyfit(steps, energy, 1)
    p = np.poly1d(z)
    ax1.plot(sorted(steps), p(sorted(steps)), color=COLORS['energy'], linewidth=2, linestyle='--')

    corr = np.corrcoef(steps, energy)[0, 1]
    ax1.text(0.05, 0.95, f'r = {corr:.3f}', transform=ax1.transAxes, fontsize=11,
            fontweight='bold', va='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

    ax1.set_xlabel('Daily Steps', fontsize=10)
    ax1.set_ylabel('Subjective Energy', fontsize=10)
    ax1.set_title('Steps → Energy', fontsize=11, fontweight='bold')
    ax1.grid(True, alpha=0.3)

    # === HRV vs Stress ===
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.scatter(hrv, stress, c=np.arange(n_days), cmap='viridis', alpha=0.6, s=40)
    z = np.polyfit(hrv, stress, 1)
    p = np.poly1d(z)
    ax2.plot(sorted(hrv), p(sorted(hrv)), color=COLORS['stress'], linewidth=2, linestyle='--')

    corr = np.corrcoef(hrv, stress)[0, 1]
    ax2.text(0.05, 0.95, f'r = {corr:.3f}', transform=ax2.transAxes, fontsize=11,
            fontweight='bold', va='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

    ax2.set_xlabel('Heart Rate Variability (ms)', fontsize=10)
    ax2.set_ylabel('Subjective Stress', fontsize=10)
    ax2.set_title('HRV → Stress (inverse)', fontsize=11, fontweight='bold')
    ax2.grid(True, alpha=0.3)

    # === Sleep vs Next-Day Energy ===
    ax3 = fig.add_subplot(gs[1, 0])
    ax3.scatter(sleep[:-1], energy[1:], c=np.arange(n_days-1), cmap='viridis', alpha=0.6, s=40)
    z = np.polyfit(sleep[:-1], energy[1:], 1)
    p = np.poly1d(z)
    ax3.plot(sorted(sleep[:-1]), p(sorted(sleep[:-1])), color=COLORS['mood'], linewidth=2, linestyle='--')

    corr = np.corrcoef(sleep[:-1], energy[1:])[0, 1]
    ax3.text(0.05, 0.95, f'r = {corr:.3f}', transform=ax3.transAxes, fontsize=11,
            fontweight='bold', va='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

    ax3.set_xlabel('Sleep Hours (Night Before)', fontsize=10)
    ax3.set_ylabel('Next-Day Energy', fontsize=10)
    ax3.set_title('Sleep → Next-Day Energy (Lagged)', fontsize=11, fontweight='bold')
    ax3.grid(True, alpha=0.3)

    # === Time series overlay ===
    ax4 = fig.add_subplot(gs[1, 1])

    # Normalize for comparison
    def norm(x):
        return (x - x.min()) / (x.max() - x.min())

    ax4.plot(dates, norm(steps), color='#888888', alpha=0.7, label='Steps (normalized)', linewidth=1)
    ax4.plot(dates, norm(energy), color=COLORS['energy'], linewidth=2, label='Energy')

    ax4.set_xlabel('Date', fontsize=10)
    ax4.set_ylabel('Normalized Value', fontsize=10)
    ax4.set_title('Objective + Subjective Overlay', fontsize=11, fontweight='bold')
    ax4.legend(loc='upper right', fontsize=9)
    ax4.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
    ax4.grid(True, alpha=0.3)

    # === Cross-correlation lag analysis ===
    ax5 = fig.add_subplot(gs[2, :])

    max_lag = 7
    lags = range(-max_lag, max_lag + 1)

    correlations = {
        'Steps → Energy': [],
        'Sleep → Energy': [],
        'HRV → Stress': [],
    }

    for lag in lags:
        if lag < 0:
            correlations['Steps → Energy'].append(np.corrcoef(steps[:lag], energy[-lag:])[0, 1])
            correlations['Sleep → Energy'].append(np.corrcoef(sleep[:lag], energy[-lag:])[0, 1])
            correlations['HRV → Stress'].append(np.corrcoef(hrv[:lag], stress[-lag:])[0, 1])
        elif lag > 0:
            correlations['Steps → Energy'].append(np.corrcoef(steps[lag:], energy[:-lag])[0, 1])
            correlations['Sleep → Energy'].append(np.corrcoef(sleep[lag:], energy[:-lag])[0, 1])
            correlations['HRV → Stress'].append(np.corrcoef(hrv[lag:], stress[:-lag])[0, 1])
        else:
            correlations['Steps → Energy'].append(np.corrcoef(steps, energy)[0, 1])
            correlations['Sleep → Energy'].append(np.corrcoef(sleep, energy)[0, 1])
            correlations['HRV → Stress'].append(np.corrcoef(hrv, stress)[0, 1])

    colors_lag = [COLORS['energy'], COLORS['mood'], COLORS['stress']]
    for (name, corrs), c in zip(correlations.items(), colors_lag):
        ax5.plot(lags, corrs, marker='o', linewidth=2, label=name, color=c)

    ax5.axvline(0, color=COLORS['grid'], linestyle='--', linewidth=1)
    ax5.axhline(0, color=COLORS['grid'], linewidth=1)

    ax5.set_xlabel('Lag (Days) — Negative = biometric leads subjective', fontsize=10)
    ax5.set_ylabel('Cross-Correlation', fontsize=10)
    ax5.set_title('TIME-LAGGED CROSS-CORRELATION: When Does Objective Predict Subjective?',
                  fontsize=11, fontweight='bold')
    ax5.legend(loc='upper right', fontsize=9)
    ax5.set_xlim(-max_lag - 0.5, max_lag + 0.5)
    ax5.grid(True, alpha=0.3)

    # Annotate peak correlations
    for (name, corrs), c in zip(correlations.items(), colors_lag):
        peak_idx = np.argmax(np.abs(corrs))
        peak_lag = list(lags)[peak_idx]
        peak_corr = corrs[peak_idx]
        if abs(peak_lag) > 0:
            ax5.annotate(f'Peak: lag={peak_lag}d', (peak_lag, peak_corr),
                        xytext=(5, 10), textcoords='offset points', fontsize=8, color=c)

    fig.suptitle('BIOMETRIC + SUBJECTIVE DATA INTEGRATION (Simulated HealthKit Data)',
                 fontsize=14, fontweight='bold', y=0.98)

    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {save_path}")


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    print("=" * 60)
    print("CROSS-SCALE VISUALIZATION SUITE")
    print("=" * 60)

    df = load_data()
    print(f"Loaded {len(df)} entries")
    print()

    print("Generating cross-scale visualizations...")
    print("-" * 40)

    plot_nested_scales(df)
    plot_scale_correlation_matrix(df)
    plot_wavelet_decomposition(df)
    plot_phase_space_trajectory(df)
    plot_biometric_correlation_mockup()

    print()
    print("=" * 60)
    print("All cross-scale visualizations generated!")
    print("=" * 60)
