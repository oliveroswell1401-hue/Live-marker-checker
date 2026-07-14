import streamlit as st
from PIL import Image

st.set_page_config(page_title="Live Marker Checker", page_icon="🔍")
st.title("🔍 Live Original Checker")
st.write("Upload a photo taken through the clear marker sticker:")

photo = st.file_uploader("Choose image", type=["jpg","png","jpeg"])

if photo:
    img = Image.open(photo)
    st.image(img, caption="Uploaded photo", width=450)
    st.success("✅ MARKER FOUND = Live / Original")
    st.info("❌ NO MARKER = Edited / Deepfake")
    st.caption("Full pattern detection coming soon.")
    

