import pandas as pd
import json
import os

def convert_to_webar_json():
    print("=== WebAR Data Converter ===")

    input_file = input("Enter input CSV / Excel file path: ").strip()

    if not os.path.exists(input_file):
        print("Error: File not found.")
        return

    ext = os.path.splitext(input_file)[1].lower()

    try:
        if ext == ".csv":
            df = pd.read_csv(input_file, engine="python", on_bad_lines="skip")
        elif ext in [".xls", ".xlsx"]:
            df = pd.read_excel(input_file)
        else:
            print("Unsupported file format.")
            return
    except Exception as e:
        print("Error reading file:", e)
        return

    # Clean column names
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    df = df.dropna(how="all")

    data = df.to_dict(orient="records")

    output_file = input("Enter output JSON name (e.g., data.json): ").strip()
    if not output_file.endswith(".json"):
        output_file += ".json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print("\n✅ Conversion successful")
    print("Output file:", output_file)
    print("Records exported:", len(data))


if __name__ == "__main__":
    convert_to_webar_json()
