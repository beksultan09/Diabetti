from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import joblib


model = joblib.load('model.pkl')
scaler = joblib.load('scaler (1).pkl')

Diabetes_app = FastAPI()


class DiabetesSchema(BaseModel):
    pregnancies:int
    glucose:int
    bloodPressure:int
    skinThickness:int
    insulin:int
    BMI:float
    diabetesPedigreeFunction:float
    age:int


@Diabetes_app.post('/predict/',response_model=dict)
async  def check_diabetes_account(diabetes:DiabetesSchema):
    diabetes_dict = diabetes.dict()


    diabetes_data = list(diabetes_dict.values())
    scaled_data = scaler.transform([diabetes_data])
    pred = model.predict(scaled_data)[0]
    final_pred = 'YES' if pred == 1 else 'NO'
    return {'answer': final_pred}

if __name__ == '__main__':
    uvicorn.run(Diabetes_app,host='127.0.0.1',port=8000)

