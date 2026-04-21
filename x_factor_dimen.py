import re
import os

def scale_dimens(input_file: str, scale_factor: float):
    base_name, ext = os.path.splitext(input_file)
    scale_str = f"{scale_factor:.2f}".rstrip("0").rstrip(".").replace(".", "x")
    output_file = f"{base_name}_{scale_str}{ext}"

    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    pattern = re.compile(r'<dimen name="(x\d+)(dp|sp)">([\d.]+)(dp|sp)</dimen>')
    other_dimen_pattern = re.compile(r'<dimen name="([^"]+)">([\d.]+)(dp|sp)</dimen>')

    scaled_lines = []
    original_count = 0
    scaled_count = 0

    scaled_values = {}  # To track scaled values for matching

    for line in lines:
        match = pattern.search(line)
        if match:
            original_count += 1
            name, unit, value, _ = match.groups()
            scaled_val = round(float(value) * scale_factor, 2)
            scaled_line = f'        <dimen name="{name}{unit}">{scaled_val:.2f}{unit}</dimen>\n'
            scaled_lines.append(scaled_line)
            scaled_values[f"{float(value):.2f}{unit}"] = f"{scaled_val:.2f}{unit}"
            scaled_count += 1
        else:
            # Update lines like <dimen name="bottom_sheet_height">450.00dp</dimen>
            match2 = other_dimen_pattern.search(line)
            if match2:
                dimen_name, val, unit = match2.groups()
                key = f"{float(val):.2f}{unit}"
                if key in scaled_values:
                    new_val = scaled_values[key]
                    new_line = f'        <dimen name="{dimen_name}">{new_val}</dimen>\n'
                    scaled_lines.append(new_line)
                else:
                    scaled_lines.append(line)
            else:
                scaled_lines.append(line)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.writelines(scaled_lines)

    print("=== Summary ===")
    print(f"Original dimension entries: {original_count}")
    print(f"Scaled dimension entries:   {scaled_count}")
    print(f"Output file: {output_file} (Scale factor: {scale_factor})")

# === USAGE ===
if __name__ == "__main__":
    scale_dimens("dimens.xml", 1.1)  # Change 1.15 to your desired scale factor
