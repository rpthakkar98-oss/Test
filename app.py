import streamlit as st
from openai import OpenAI
from PIL import Image

st.set_page_config(page_title="AI Intraday Trade Assistant", layout="centered")

st.title("📈 AI Intraday Trade Assistant")
st.write("Upload chart → Get Entry, SL, Target")

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

uploaded_file = st.file_uploader("Upload chart screenshot", type=["png", "jpg", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Chart", use_column_width=True)

    if st.button("Analyze Trade Setup"):
        with st.spinner("Analyzing chart..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": """
You are a professional intraday trader.
Analyze this chart for Indian stock/index/crypto on 5m or 15m.

Give:
- Buy/Sell/No Trade
- Entry zone
- Stop loss
- Target 1 & Target 2
- Risk reward
- Reason

Follow best practices:
EMA, structure, support/resistance, RR >= 1:2
"""
                            },
                            {
                                "type": "image_url",
                                "image_url": {"url": "attachment://chart.png"}
                            }
                        ]
                    }
                ],
                max_tokens=400
            )

            st.success("Analysis Complete")
            st.markdown(response.choices[0].message.content)
