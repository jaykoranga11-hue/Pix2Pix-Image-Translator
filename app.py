
import os
import glob
import subprocess

import gradio as gr

from PIL import Image


REPO_URL = "https://github.com/junyanz/pytorch-CycleGAN-and-pix2pix.git"

PROJECT_DIR = "/tmp/pix2pix"

MODEL_NAME = "facades_label2photo_pretrained"


def setup_pix2pix():

    if not os.path.exists(PROJECT_DIR):

        subprocess.run(
            [
                "git",
                "clone",
                REPO_URL,
                PROJECT_DIR
            ],
            check=True
        )

    model_path = os.path.join(
        PROJECT_DIR,
        "checkpoints",
        MODEL_NAME,
        "latest_net_G.pth"
    )

    if not os.path.exists(model_path):

        subprocess.run(
            [
                "bash",
                "./scripts/download_pix2pix_model.sh",
                "facades_label2photo"
            ],
            cwd=PROJECT_DIR,
            check=True
        )


setup_pix2pix()


def translate_image(input_image):

    if input_image is None:
        return None

    input_dir = os.path.join(
        PROJECT_DIR,
        "gradio_input"
    )

    os.makedirs(
        input_dir,
        exist_ok=True
    )

    for file in glob.glob(
        os.path.join(input_dir, "*")
    ):
        os.remove(file)

    image_path = os.path.join(
        input_dir,
        "input.png"
    )

    input_image = input_image.convert("RGB")

    input_image.save(image_path)

    command = [
        "python",
        "test.py",
        "--dataroot",
        input_dir,
        "--name",
        MODEL_NAME,
        "--model",
        "test",
        "--dataset_mode",
        "single",
        "--direction",
        "BtoA",
        "--num_test",
        "1",
        "--no_dropout"
    ]

    subprocess.run(
        command,
        cwd=PROJECT_DIR,
        check=True
    )

    result_files = glob.glob(
        os.path.join(
            PROJECT_DIR,
            "results",
            MODEL_NAME,
            "test_latest",
            "images",
            "*_fake.png"
        )
    )

    result_files.sort(
        key=os.path.getmtime,
        reverse=True
    )

    return Image.open(
        result_files[0]
    ).copy()


demo = gr.Interface(

    fn=translate_image,

    inputs=gr.Image(
        type="pil",
        label="Upload Facade Label Image"
    ),

    outputs=gr.Image(
        type="pil",
        label="Generated Facade Image"
    ),

    title="🏢 Pix2Pix Image-to-Image Translator",

    description="""
Image-to-image translation using a pre-trained Pix2Pix
conditional Generative Adversarial Network (cGAN).

Upload a facade label image to generate a building facade.
"""
)


if __name__ == "__main__":

    demo.launch()
