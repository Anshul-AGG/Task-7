import os
from PIL import Image

def resize_images(input_dir, output_dir, target_size):

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created directory: {output_dir}")

    valid_extensions = (".jpg", ".jpeg", ".png", ".bmp", ".gif")

    for filename in os.listdir(input_dir):
        if filename.lower().endswith(valid_extensions):
            try:
                input_path = os.path.join(input_dir, filename)
                output_path = os.path.join(output_dir, filename)

                with Image.open(input_path) as img:
                    resized_img = img.resize(target_size)

                    resized_img.save(output_path)
                    print(f"Resized and saved: {filename}")

            except Exception as e:
                print(f"Failed to process {filename}: {e}")


input_folder = "my_images"
output_folder = "resized_images"
new_size = (800, 600)

if not os.path.exists(input_folder):
    os.makedirs(input_folder)
    print(f"Please put some images inside the '{input_folder}' directory.")
else:
    resize_images(input_folder, output_folder, new_size)
