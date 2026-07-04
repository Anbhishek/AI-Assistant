import streamlit as st


def add_starfield_background():
    st.markdown(
        """
        <style>
        .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
            background: #0d0d1a !important;
        }

        .stars-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            pointer-events: none;
            z-index: 9999;
        }
        ...
        .stars-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            pointer-events: none;
            z-index: 9999;
        }

        .stars, .stars2, .stars3 {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-repeat: repeat;
        }

        .stars {
            background-image:
                radial-gradient(3px 3px at 20px 30px, #fff, transparent),
                radial-gradient(3px 3px at 90px 120px, #fff, transparent),
                radial-gradient(2px 2px at 160px 60px, #fff, transparent),
                radial-gradient(2px 2px at 230px 180px, #fff, transparent),
                radial-gradient(3px 3px at 300px 90px, #fff, transparent),
                radial-gradient(2px 2px at 50px 200px, #fff, transparent),
                radial-gradient(3px 3px at 400px 40px, #fff, transparent);
            background-size: 500px 500px;
            animation: moveStars 80s linear infinite, twinkle 3s ease-in-out infinite alternate;
        }

        .stars2 {
            background-image:
                radial-gradient(2px 2px at 60px 80px, #fff, transparent),
                radial-gradient(2px 2px at 140px 30px, #fff, transparent),
                radial-gradient(3px 3px at 200px 150px, #fff, transparent),
                radial-gradient(2px 2px at 280px 200px, #fff, transparent),
                radial-gradient(3px 3px at 350px 60px, #fff, transparent);
            background-size: 600px 600px;
            animation: moveStars 120s linear infinite, twinkle 4s ease-in-out infinite alternate;
        }

        .stars3 {
            background-image:
                radial-gradient(2px 2px at 100px 100px, #fff, transparent),
                radial-gradient(2px 2px at 250px 50px, #fff, transparent),
                radial-gradient(3px 3px at 320px 220px, #fff, transparent);
            background-size: 700px 700px;
            animation: moveStars 160s linear infinite reverse, twinkle 5s ease-in-out infinite alternate;
        }

        @keyframes moveStars {
            from { background-position: 0 0; }
            to { background-position: -1000px 500px; }
        }

        @keyframes twinkle {
            0%   { opacity: 0.2; }
            50%  { opacity: 1; }
            100% { opacity: 0.2; }
        }
        </style>

        <div class="stars-overlay">
            <div class="stars"></div>
            <div class="stars2"></div>
            <div class="stars3"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
