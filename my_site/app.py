import streamlit as st
import time

st.set_page_config(page_title="Тест: Кто ты?", page_icon="🧠")

st.title("Психологический тест: Кто ты? 🧠")
st.write("Ответь честно на 3 вопроса, чтобы нейросеть определила твой психотип.")
st.divider()

q1 = st.radio("1. Ты часто принимаешь решения на эмоциях?", ["Да", "Нет"], index=None)
q2 = st.radio("2. Любишь ли ты спонтанные приключения?", ["Да", "Нет"], index=None)
q3 = st.radio("3. Считаешь себя лидером в компании?", ["Да", "Нет"], index=None)

st.write("")

if st.button("Узнать результат", type="primary"):
    if q1 is None or q2 is None or q3 is None:
        st.warning("⚠️ Сначала ответь на все вопросы!")
    else:
        with st.spinner("Нейросеть анализирует твои ответы..."):
            time.sleep(2)
        
        st.balloons()
        
        st.markdown(
            "<h1 style='text-align: center; color: #FF4B4B;'> Машка маска бог 🎉</h1>", 
            unsafe_allow_html=True
        )
        
        st.image("result.png", use_container_width=True)
        st.image("my_site/result.png", use_container_width=True)
