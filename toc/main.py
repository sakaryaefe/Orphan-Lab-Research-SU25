import os
from bokeh.io import output_file, save
from constants import FILE_PATHS, OUTPUT_DIR
from etl import process_toc_data
from plotting import generate_plots_for_file, create_combined_standards_plot

def process_file(file_path, all_standards):
    df, std_df, _, _ = process_toc_data(file_path)
    if df is None:
        print(f"No valid TOC data found in {file_path}")
        return

    if not std_df.empty:
        all_standards.append({
            "Date": std_df["Date"].iloc[0],
            "PeakArea": std_df["PeakArea"].values,
            "Concentration": std_df["Concentration"].values
        })

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    all_standards = []

    for file_path in FILE_PATHS:
        process_file(file_path, all_standards)
        df, std_df, slope, intercept = process_toc_data(file_path)
        generate_plots_for_file(df, std_df, slope, intercept, file_path)

    p_all_std = create_combined_standards_plot(all_standards)
    if p_all_std:
        combined_output = os.path.join(OUTPUT_DIR, "All_Standards_Combined.html")
        output_file(combined_output)
        save(p_all_std)
        print(f"Saved: {combined_output}")

if __name__ == "__main__":
    main()
    