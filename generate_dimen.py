# Function to generate dimens for xdp and xsp with dynamic value for bottom_sheet_height
def generate_dimens():
    dimens = []

    # Start XML content
    dimens.append('<?xml version="1.0" encoding="utf-8"?>')
    dimens.append('<resources>')

    # Generate xdp for 1 to 50 (increment by 1)
    for i in range(1, 51):
        dimens.append(f'        <dimen name="x{i}dp">{i:.2f}dp</dimen>')
    
    # Generate xdp for 50 to 500 (increment by 5)
    for i in range(50, 501, 5):
        dimens.append(f'        <dimen name="x{i}dp">{i:.2f}dp</dimen>')

    dimens.append(f'\n\n\n')

    # Generate xsp for 1 to 50 (increment by 1)
    for i in range(1, 51):
        dimens.append(f'        <dimen name="x{i}sp">{i:.2f}sp</dimen>')

    # Generate xsp and xsp for 50 to 500 (increment by 5)
    for i in range(50, 501, 5):
        dimens.append(f'        <dimen name="x{i}sp">{i:.2f}sp</dimen>')

    # Calculate the value for x450sp dynamically
    dynamic_value = 450  # Dynamic value for x450sp (for example, 450.00sp)

    # Reflect bottom sheet height with dynamic value from x450sp
    dimens.append(f'\n        <dimen name="bottom_sheet_height">{dynamic_value:.2f}dp</dimen>')

    # End XML content
    dimens.append('</resources>')

    return dimens

# Function to write the generated dimens to a file
def write_dimens_to_file(output_file):
    dimens = generate_dimens()

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("\n".join(dimens))

    print(f"Dimens written to {output_file}")

# === USAGE ===
if __name__ == "__main__":
    output_file = "generated_dimens.xml"
    write_dimens_to_file(output_file)
