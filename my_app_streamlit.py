import streamlit as st
from streamlit_drawable_canvas import st_canvas
import numpy as np
import tensorflow as tf
from PIL import Image

st.title("Handwritten Digit Prediction")

st.text("draw any digit from 0 to 9")

canvas = st_canvas(
    fill_color='black',
    stroke_width=12,
    stroke_color='white',
    background_color='black',
    height=280,
    width=280,
    drawing_mode='freedraw',
    key='canvas'
)

if st.button('Predict'):
    if canvas.image_data is not None:
        img = Image.fromarray((canvas.image_data[:,:,0]).astype('uint8'),mode='L')
        img = img.resize((28,28))
        img_arr = np.array(img)
        img_arr = img_arr/255.0
        img_arr = img_arr.reshape(1,28,28,1)
        model = tf.keras.models.load_model("mnist_strong_cnn.h5")
        prediction = model.predict(img_arr)
        digit = np.argmax(prediction)
        st.subheader(f"Predicted Digit: {digit}")
        st.bar_chart(prediction[0])
    else:
        st.warning("canvas is empty")
st.markdown('---')
st.write("Made by: Amon Harsh")