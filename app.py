from fastapi import FastAPI, UploadFile, File
import shutil
from predict import predict_image

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Image Prediction API is running"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = predict_image(file_path)

    return {
        "prediction": result
    }