# Image Prediction API

A REST API built using FastAPI and PyTorch that predicts the content of an uploaded image using a pretrained ResNet18 deep learning model.

## Features

- Upload images through an API endpoint
- Predict image classes using AI
- Fast and lightweight API with FastAPI
- Interactive API documentation using Swagger UI
- Pretrained ResNet18 model from PyTorch

## Technologies Used

- Python 3.14
- FastAPI
- PyTorch
- Torchvision
- Pillow
- Uvicorn

## Project Structure

image-prediction-api/
│
├── app.py
├── predict.py
├── imagenet_classes.txt
├── requirements.txt
├── README.md
├── uploads/
└── venv/

## Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/image-prediction-api.git
cd image-prediction-api
```

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Prediction Endpoint

### POST /predict

Upload an image file and receive a prediction.

### Sample Response

```json
{
  "prediction": "Egyptian cat"
}
```

## Model

This project uses the pretrained ResNet18 model provided by PyTorch and trained on the ImageNet dataset containing 1000 object categories.

## Future Improvements

- Return confidence score
- Support multiple image formats
- Deploy on Render or Railway
- Dockerize the application
- Train a custom model

## Author

Ellen Joy

