
from pathlib import Path
import nibabel as nib

# Search for all NIfTI files under vvp_website
DATA_DIR = Path(__file__).parent

files = sorted(DATA_DIR.rglob("*.nii.gz"))

if not files:
    print("No .nii.gz files found.")
else:
    print(f"Found {len(files)} NIfTI files.")

    for file_path in files:
        nii = nib.load(str(file_path))
        shape = nii.shape

        print(f"\nFile: {file_path.name}")
        print(f"Shape: {shape}")

        if len(shape) == 2:
            print("Number of spatial dimensions: 2")
            print("Image is 2D.")

        elif len(shape) >= 3:
            print(f"Number of slices along axis 2: {shape[2]}")

            if len(shape) == 4:
                print(f"Number of volumes: {shape[3]}")
