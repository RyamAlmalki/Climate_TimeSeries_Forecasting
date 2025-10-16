import tensorflow as tf
import os
import zipfile

def download_jena_climate(dest_dir="../data/raw"):
    """
    Downloads the Jena Climate dataset and extracts the CSV to dest_dir.

    Parameters:
        dest_dir (str): Directory where the CSV will be saved.

    Returns:
        csv_path (str): Path to the downloaded CSV file.
    """
    os.makedirs(dest_dir, exist_ok=True)

    # Download the zip file using TensorFlow utility
    zip_path = tf.keras.utils.get_file(
        origin="https://storage.googleapis.com/tensorflow/tf-keras-datasets/jena_climate_2009_2016.csv.zip",
        fname="jena_climate_2009_2016.csv.zip",
        extract=False  # We'll handle extraction manually
    )

    # Extract the CSV
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(dest_dir)

    # Construct CSV path
    csv_path = os.path.join(dest_dir, "jena_climate_2009_2016.csv")
    print(f"Dataset downloaded and extracted to: {csv_path}")
    return csv_path


if __name__ == "__main__":
    download_jena_climate()
