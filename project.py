import numpy as np
import pandas as pd
import pickle as pkl
import streamlit as st

model=pkl.load(open("Lr_model.pkl","rb"))

st.header("House Price Predictor")

area=st.slider("Enter  a area number:",1,1000000)
bedrooms=st.slider("How bedroom is avaliable:",1,10)
bathrooms=st.slider("How bathroom is avaliable:",1,2)
stories=st.slider("How stories is avaliable:",1,20)
mainroad=st.selectbox("It is main road or not:",["yes","no"])
guestroom= st.selectbox("Have a geastroom:",["yes","no"])
basement= st.selectbox("Have a basement:",["yes","no"])
hotwaterheating=st.selectbox("Have a hotwaterheating:",["yes","no"])
airconditioning=st.selectbox("Have a airconditioning :",["yes","no"])
parking=st.slider("How parking is avaliable: ",1,5)
prefarea=st.selectbox("It is prefarea or not :",["yes","no"])
furnishingstatus=st.selectbox("Choose furnishingstatus :",["furnished","semi-furnished","unfurnished"])


if mainroad=="yes":
    mainroad=0
else :
    mainroad=1

if guestroom=="yes":
    guestroom=2
else:
    guestroom=3

if basement=="yes":
    basement=1
else:
    basement=0

if hotwaterheating=="yes":
    hotwaterheating=00
else:
    hotwaterheating=11

if airconditioning=="yes":
    airconditioning=11
else:
    airconditioning=00

if prefarea=="yes":
    prefarea=3
else:
    prefarea=2


if furnishingstatus=="furnished":
   furnishingstatus=0
elif furnishingstatus=="semi-furnished":
    furnishingstatus=1
else:
    furnishingstatus=2

input_data=(area,bedrooms,bathrooms,stories,mainroad,guestroom,basement,hotwaterheating,airconditioning,parking,prefarea,furnishingstatus)
input_data=np.array(input_data)
input_data=input_data.reshape(1,-1)

if st.button("Predict"):
    House_price=model.predict(input_data)

    display_string="price will be "+str(round(House_price[0],2))+" rs"

    st.markdown(display_string)

