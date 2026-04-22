import streamlit as st
from PIL import Image
import pickle

#load
model=pickle.load(open('diabetes_model.save','rb'))
scalar=pickle.load(open('diabetes_scaler.save','rb'))
encode=pickle.load(open('diabetics_encoder.save','rb'))
encode1=pickle.load(open('diabetics_encoder1.save','rb'))

#define function to navigate to the selected page
def navigate_to(page):
    st.session_state.current_page=page

     #initialize session state for current page
if 'current_page' not in st.session_state:
    st.session_state.current_page='home'

with st.sidebar:
    st.title('navigation')

    if st.button('home'):
        navigate_to('home')

    if st.button('symptioms'):
        navigate_to('symptioms')

    if st.button('complications'):
        navigate_to('complications')

    if st.button('management and treatments'):
        navigate_to('management')

    if st.button('prevention'):
        navigate_to('prevention')


    if st.button('check diabetes'):
        navigate_to(('check diabetes'))




if st.session_state.current_page =="home":
    st.title('diabetics prediction')
    img = Image.open (r"C:\Users\hp\OneDrive\Desktop\ml.ipynd\hand-holding-blood-glucose-meter-measuring-blood-sugar-background-is-stethoscope-chart-file_1387-942.avif" )
    st.image(img, width=500)
    st.write()
    st.write('hello hello hello hello hello hello hello hello ')








elif st.session_state.current_page == "check diabetes":
    st.title('diabetics prediction')
    
    Gender=st.radio('gender',['Female','Male'])
    gen=encode.transform([Gender])[0]

    age=st.text_input('age','text here')

    hypertension=st.radio('hypertension',['yes','no'])
    if hypertension=='yes':
        hypertension=1
    else:
        hypertension=0   

    heart_disease=st.radio('heart_disease',['yes','no'])
    if heart_disease=='yes':
        heart_disease=1
    else:
        heart_disease=0

    smoking_history=st.selectbox('smoking_history',['not current','former','no info','current','never','ever'])

    smoke_encod=encode1.transform([smoking_history])[0]


    bmi=st.text_input('BMI','text here')
    HbA1c_level=st.text_input('HbA1c_level','text here')
    bgl=st.text_input('blood glucose level','text here')      

    features=[gen,age,hypertension,heart_disease,smoke_encod,bmi,HbA1c_level,bgl]

    predict=st.button('click')
    if predict:
        pred=model.predict(scalar.transform([features]))

        if pred==1:
            st.header('indcating the presence of diabetes')
        else:
            st.header('no diabetes')