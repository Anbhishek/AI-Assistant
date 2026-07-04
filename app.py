import streamlit as st
from chatbot import ask_llm
import streamlit.components.v1 as components

st.set_page_config(page_title="AnythingGPT", page_icon="🤖", layout="wide")


# 4k UI theme
def add_starfield_background():

    st.markdown(
        """
        <style>
        #starfield-canvas {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            z-index: -1;
        }
        .stApp {
            background: #0d0d1a;
        }
        </style>

        <canvas id="starfield-canvas"></canvas>

        <script>
        function initStarfield() {
            const canvas = document.getElementById('starfield-canvas');
            if (!canvas) return;
            const ctx = canvas.getContext('2d');

            function resize() {
                canvas.width = window.innerWidth;
                canvas.height = window.innerHeight;
            }
            window.addEventListener('resize', resize);
            resize();

            const STAR_COUNT = 250;
            let stars = [];

            for (let i = 0; i < STAR_COUNT; i++) {
                stars.push({
                    x: Math.random() * canvas.width,
                    y: Math.random() * canvas.height,
                    radius: Math.random() * 1.5 + 0.3,
                    speedX: (Math.random() - 0.5) * 0.3,
                    speedY: (Math.random() - 0.5) * 0.3,
                    alpha: Math.random(),
                    delta: Math.random() * 0.02 + 0.005
                });
            }

            function draw() {
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                for (let star of stars) {
                    star.alpha += star.delta;
                    if (star.alpha <= 0 || star.alpha >= 1) star.delta = -star.delta;

                    star.x += star.speedX;
                    star.y += star.speedY;

                    if (star.x < 0) star.x = canvas.width;
                    if (star.x > canvas.width) star.x = 0;
                    if (star.y < 0) star.y = canvas.height;
                    if (star.y > canvas.height) star.y = 0;

                    ctx.beginPath();
                    ctx.arc(star.x, star.y, star.radius, 0, Math.PI * 2);
                    ctx.fillStyle = `rgba(255, 255, 255, ${star.alpha})`;
                    ctx.fill();
                }
                requestAnimationFrame(draw);
            }
            draw();
        }

        // Streamlit re-runs scripts on rerender, so we guard against duplicate canvases
        if (!window.starfieldStarted) {
            window.starfieldStarted = true;
            initStarfield();
        }
        </script>
        """,
        unsafe_allow_html=True,
    )


add_starfield_background()

st.title("🤖 AnythingGPT")
st.caption("Your Personal AI Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        add_starfield_background()

prompt = st.chat_input("Ask AnythingGPT...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            print(">>> Sending request to Ollama...")
            response = ask_llm(st.session_state.messages)
            print(">>> Got response:", response)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
