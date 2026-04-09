import streamlit as st
import requests

from main import Diabetes_app

st.title("Diabetes")

api_url = "http://127.0.0.1:8000/predict"

pregnancies = st.number_input("Kол-во беременностей", min_value=0, max_value=20)
glucose = st.number_input("Уровень Глюкозы", min_value=0, max_value=200)
blood_pressure = st.number_input("Диастолическое Давление", min_value=0, max_value=150)
skin_thickness = st.number_input("Толщина Кожной Складки", min_value=0, max_value=100)
insulin = st.number_input("Уровень Инсулина", min_value=0, max_value=900)
bmi = st.number_input("Индекс Массы Тела", min_value=0.0, max_value=70.0)
dpf = st.number_input("Наследственный Фактор", min_value=0.0,)
age = st.number_input("Вцозраст", min_value=1, max_value=120,)

data = {
        "pregnancies": pregnancies,
        "glucose": glucose,
        "bloodPressure": blood_pressure,
        "skinThickness": skin_thickness,
        "insulin": insulin,
        "BMI": bmi,
        "diabetesPedigreeFunction": dpf,
        "age": age
    }
if st.button("Проверка"):
    try:
        answer = requests.post(api_url, json=data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            # st.success(f"Результат: {result.get('result')}")
            st.json(result)
        else:
            st.error(f'Ошибка: {answer.status_code}')

    except requests.exceptions.RequestException:
        st.error('Не удалось подключиться к API')

