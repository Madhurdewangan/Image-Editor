import streamlit as st
import numpy as np
from PIL import Image

st.title("Image Editor",text_alignment="center",width="stretch")

# Upload image
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    img_array = np.array(image).astype(np.float32)

    col1,col2=st.columns(2)
    
    with col1:
        st.subheader("Original Image")
        st.image(image,width=150)

    # Controls
    brightness = st.slider("Brightness", -100, 100, 0)
    contrast = st.slider("Contrast", 0.5, 3.0, 1.0)
    gamma = st.slider("Gamma Correction", 0.1, 3.0, 1.0)

    # Apply brightness
    edited = img_array + brightness

    # Apply contrast
    edited = (edited - 127.5) * contrast + 127.5

    # Apply gamma correction
    edited = 255 * ((edited / 255) ** gamma)

    # Clip values to valid range
    edited = np.clip(edited, 0, 255).astype(np.uint8)

    edited_image = Image.fromarray(edited)
    with col2:
        st.subheader("Edited Image")
        st.image(edited_image,width=150)

    # Download button
    st.download_button(
        label="Download Image",
        data=edited_image.tobytes(),
        file_name="edited_image.png",
        mime="image/png"
    )