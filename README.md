# 🏢 Pix2Pix Image-to-Image Translator

An image-to-image translation application implemented using a Conditional Generative Adversarial Network (cGAN) called Pix2Pix.

The application converts facade label images into generated building facade images using a pre-trained Pix2Pix model.

## 🚀 Live Demo

Try the deployed application on Hugging Face Spaces:

Add your Hugging Face Space URL here after deployment.

## 📌 Project Overview

The objective of this project is to implement image-to-image translation using a Conditional Generative Adversarial Network (cGAN).

Pix2Pix is an image-to-image translation model that learns a mapping between paired input and output images.

In this project, a pre-trained Pix2Pix model is used to translate facade label maps into realistic building facade images.

## ✨ Features

- Image-to-image translation
- Conditional Generative Adversarial Network (cGAN)
- Pre-trained Pix2Pix model
- Facade label to building image generation
- Interactive image upload
- Automatic image translation
- Gradio web interface
- Hugging Face Spaces deployment

## 🛠️ Technologies Used

- Python
- PyTorch
- Pix2Pix
- Conditional GAN (cGAN)
- Torchvision
- Pillow
- Gradio
- Google Colab
- Hugging Face Spaces

## 📂 Project Structure

```text
Pix2Pix-Image-Translator/
│
├── app.py
├── requirements.txt
└── README.md
```

### app.py

Contains the Pix2Pix model setup, image translation function, and Gradio web interface.

### requirements.txt

Contains the Python libraries required to run the application.

## ⚙️ How It Works

1. The user uploads a facade label image.
2. The input image is converted into RGB format.
3. The image is resized to the required Pix2Pix input size.
4. The input is passed to the pre-trained Pix2Pix generator.
5. The generator performs image-to-image translation.
6. A building facade image is generated.
7. The translated image is displayed using the Gradio interface.

## 🧠 Pix2Pix Architecture

Pix2Pix uses a Conditional Generative Adversarial Network consisting of two neural networks:

### Generator

The generator converts the input image into a translated output image.

```text
Facade Label Image
        ↓
    Generator
        ↓
Generated Building Image
```

### Discriminator

The discriminator evaluates whether the generated image is real or fake.

```text
Input Image + Output Image
            ↓
       Discriminator
            ↓
        Real / Fake
```

The Generator and Discriminator compete during training, which improves the quality of generated images.

## 🔄 Image Translation Process

```text
Facade Label Map
       ↓
Preprocessing
       ↓
Pix2Pix Generator
       ↓
Image Translation
       ↓
Generated Building Facade
```

## 💻 Run Locally

Clone the repository:

```bash
git clone https://github.com/jaykoranga11-hue/Pix2Pix-Image-Translator.git
```

Open the project directory:

```bash
cd Pix2Pix-Image-Translator
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

## 📝 Usage

1. Open the Pix2Pix Image Translator.
2. Upload a facade label image.
3. Wait for the Pix2Pix model to process the image.
4. View the generated building facade image.

> Note: The pre-trained model is designed for facade label-to-photo translation. For better results, use facade label map images as input.

## 🎯 Project Objective

The main objective of this project is to understand image-to-image translation and implement a Conditional Generative Adversarial Network using the Pix2Pix architecture.

This project demonstrates how generative models can learn mappings between paired images and generate translated visual outputs.

## 👨‍💻 Author

**Vedant Tewari**

GitHub: https://github.com/jaykoranga11-hue

## 📄 License

This project is developed for educational and learning purposes.
