import numpy as np
import re
import os
from bokeh.plotting import figure, save
from bokeh.layouts import column
from bokeh.io import output_file
from bokeh.models import Label
from bokeh.palettes import Category10
from constants import COLORS, OUTPUT_DIR

def plot_std(title, peak_area, std_conc, slope, intercept, color=COLORS["standard"]):
    p = figure(title=title, x_axis_label="Peak Area", y_axis_label="Concentration (ppm)", width=700, height=400)
    p.scatter(peak_area, std_conc, size=8, color=color, alpha=0.6, legend_label="Standards")
    x_fit = np.linspace(min(peak_area), max(peak_area), 100)
    y_fit = slope * x_fit + intercept
    p.line(x_fit, y_fit, color=color, line_width=2, legend_label="Fit Line")
    eq = f"ppm = {slope:.4f} × Peak Area + {intercept:.2f}"
    label = Label(x=min(peak_area), y=max(std_conc)*0.9, text=eq, text_font_size="10pt")
    p.add_layout(label)
    p.legend.location = "top_left"
    return p

def plot_group_data(df, group, title, color, x_label="Run Index", y_label="Peak Area"):
    sub_df = df[df["Group"] == group]
    if sub_df.empty:
        return None
    p = figure(title=title, x_axis_label=x_label, y_axis_label=y_label, width=700, height=300)
    x = np.arange(1, len(sub_df) + 1)
    y = sub_df["PeakArea"].values
    p.scatter(x, y, size=8, color=color, alpha=0.6)
    return p

def plot_sample_data(df, base_name, sample_groups):
    horizons_data = {label: runs for label, runs in sample_groups.items() if label.startswith(base_name)}
    if not horizons_data:
        return None

    def sort_key(horizon):
        if 'Top' in horizon:
            return (0, 0)
        elif 'mm' in horizon:
            match = re.search(r'(\d+)mm', horizon)
            return (1, int(match.group(1))) if match else (2, 0)
        return (2, 0)

    sorted_horizons = sorted(horizons_data.keys(), key=sort_key)
    p = figure(title=f"Sample Group: {base_name}", 
               x_axis_label="Depth Horizon", 
               y_axis_label="Peak Area", 
               width=1000, height=500,
               x_range=sorted_horizons)

    for i, horizon in enumerate(sorted_horizons):
        runs = horizons_data[horizon]
        peak_areas = [run["PeakArea"] for run in runs]
        estimated_ppms = [run["Estimated_ppm"] for run in runs]
        for j, (peak_area, ppm) in enumerate(zip(peak_areas, estimated_ppms)):
            color = COLORS["sample"][j % len(COLORS["sample"])]
            p.scatter([i], [peak_area], size=10, color=color, alpha=0.7, legend_label=f"Run {j+1}" if i == 0 else "")
            p.text([i], [peak_area], text=[f"{ppm:.1f} ppm"], text_font_size="8pt", text_align="center", text_baseline="bottom")

    p.xaxis.major_label_orientation = 45
    p.legend.location = "top_left"
    return p

def create_combined_standards_plot(all_standards):
    if not all_standards:
        print("No standard data found to combine")
        return None

    p = figure(title="All Standards Combined",
              x_axis_label="Peak Area",
              y_axis_label="Concentration (ppm)",
              width=800, height=500)

    colors = Category10[10]

    for i, std_data in enumerate(all_standards):
        color = colors[i % len(colors)]
        peak_area = std_data["PeakArea"]
        concentration = std_data["Concentration"]
        date = std_data["Date"]

        p.scatter(peak_area, concentration, size=8, color=color, alpha=0.6, legend_label=date)

        if len(peak_area) > 1:
            slope, intercept = np.polyfit(peak_area, concentration, 1)
            x_fit = np.linspace(min(peak_area), max(peak_area), 100)
            y_fit = slope * x_fit + intercept
            p.line(x_fit, y_fit, color=color, line_width=2, legend_label=f"{date} fit")

    p.legend.title = "Standard Dates"
    p.legend.location = "top_left"
    p.legend.click_policy = "hide"
    return p

def generate_plots_for_file(df, std_df, slope, intercept, file_path):
    if df is None:
        return

    plots = []

    if not std_df.empty:
        plots.append(plot_std("Standard Curve", 
                            std_df["PeakArea"].values,
                            std_df["Concentration"].values, 
                            slope, intercept))

    for group, title, color in [("Reagent", "Reagent Water", COLORS["reagent"]), 
                              ("Clean Up", "Clean Up Runs", COLORS["cleanup"])]:
        p = plot_group_data(df, group, title, color)
        if p: plots.append(p)

    sample_df = df[df["Group"] == "Sample"]
    sample_groups = {}
    for _, row in sample_df.iterrows():
        sample_groups.setdefault(row["RunLabel"], []).append(row)

    base_names = {label.split('_')[0] + '_' + label.split('_')[1] for label in sample_groups.keys()}
    for base_name in sorted(base_names):
        p = plot_sample_data(df, base_name, sample_groups)
        if p: plots.append(p)

    for label, title, color in [("Standard", "Final Standards", COLORS["standard"]), 
                              ("Reagent", "Final Reagent Water", COLORS["reagent"]), 
                              ("Clean Up", "Final Clean Up", COLORS["cleanup"])]:
        p = plot_group_data(df, label, title, color)
        if p: plots.append(p)

    if plots:
        output_name = os.path.join(OUTPUT_DIR, 
                                 os.path.splitext(os.path.basename(file_path))[0] + "_TOC_Analysis.html")
        output_file(output_name)
        save(column(*plots))
        print(f"Saved: {output_name}")
        