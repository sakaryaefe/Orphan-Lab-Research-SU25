SURF 2025 – TOC & HOBO Data Analysis Toolkit

This repository contains Python scripts developed during my Summer Undergraduate Research Fellowship (SURF) at Caltech. The goal is to support analysis of algal-microbial carbon sequestration experiments through automated processing of:

TOC analyzer data (for estimating total organic carbon)

HOBO temperature logger data (for environmental stress patterns)

🧪 Modules and Functionality

main.py

- Calls the functions as needed.
- The mother function that controls and regulates everything in TOC calibration curve and sample plotting code.
- The main entry-point for analyzing TOC data end-to-end.
- Loads and classifies data via etl.py
- Runs plotting and ppm estimation using plotting.py
- Produces one HTML report per file, plus consolidated views

etl.py
- Cleans and organizes raw TOC files into usable DataFrames.
- Detects and categorizes rows (standards, samples, reagents, etc.)
- Extracts numeric concentration and depth from messy labels
- Ensures format consistency across files

plotting.py

- Creates Bokeh plots to compare peak areas and estimated ppm across samples.
- Groups data by location (e.g., RSC_A, KML_C)
- X-axis: Depth horizon (Top, 1400 mm, 1750 mm)
- Y-axis: Peak Area, with optional overlay of ppm estimates

Example Output:

<img width="2000" height="1000" alt="bokeh_plot 32131321" src="https://github.com/user-attachments/assets/2995e79d-8d06-4e4d-bd1d-935e7d97088b" />

<img width="2000" height="1000" alt="bokeh_plot 41234123123" src="https://github.com/user-attachments/assets/888ae4ed-6c62-4bd3-b79c-bb3fd70c469e" />

<img width="2000" height="1000" alt="bokeh_plot 123123123" src="https://github.com/user-attachments/assets/eda1d59e-0b72-4279-aa41-68651e1d59d0" />


hobo_data_plotter.py

- Visualizes HOBO temperature data over 24-hour aligned windows.
- Processes logger files for multiple days and locations
- Aligns timestamps to show daily heat cycles
- Useful for correlating environmental stress with TOC changes

Example Output:

<img width="800" height="400" alt="20250725_hobo_data_temp" src="https://github.com/user-attachments/assets/84a10b33-115a-4c9c-afc2-725466f0c5a4" />










📁 File Organization
bash
Copy
Edit
data/
├── raw/
│   ├── toc/      ← TOC .csv/.txt files
│   └── hobo/     ← HOBO logger files

experiments/
└── exploratory/Efe/images/  ← Plots and HTML outputs

figures/
├── toc_calibration_curve.png
├── sample_horizon_plot.png
└── hobo_temp_plot.png
Running the Code
TOC Standard Curve:

bash
Copy
Edit
python main.py

HOBO Temperature Visualization:

bash
Copy
Edit
python hobo_data_plotter.py

Future Development
1. Merging HOBO and TOC timelines to detect heat-related carbon shifts

1. Automatic outlier detection in TOC measurements

1. Using calibration models across dates for continuity

1. Plot smoothing and hover tooltips

