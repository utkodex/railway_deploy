import streamlit as st
import subprocess
import os

# Page configuration
st.set_page_config(
    page_title="Railway Hello App",
    page_icon="🚀",
    layout="centered"
)

# Custom CSS for premium look
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #f8fafc;
    }
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3em;
        background: linear-gradient(90deg, #6366f1 0%, #a855f7 100%);
        color: white;
        font-weight: bold;
        border: none;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4);
        background: linear-gradient(90deg, #4f46e5 0%, #9333ea 100%);
    }
    .result-container {
        background: rgba(255, 255, 255, 0.05);
        padding: 2rem;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-top: 2rem;
        text-align: center;
        backdrop-filter: blur(10px);
    }
    .hello-text {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(to right, #60a5fa, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    st.title("🚀 Railway Deployment Demo")
    st.write("Click the button below to execute `hello.py` and see the result.")

    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.button("Run hello.py"):
            try:
                # Run the python script and capture output
                result = subprocess.check_output(["python", "hello.py"], stderr=subprocess.STDOUT)
                output = result.decode("utf-8").strip()
                
                st.markdown(f"""
                    <div class="result-container">
                        <p style="color: #94a3b8; margin-bottom: 0.5rem;">Output from hello.py:</p>
                        <h1 class="hello-text">{output}</h1>
                    </div>
                """, unsafe_allow_html=True)
                
                st.balloons()
            except Exception as e:
                st.error(f"Error running script: {e}")

    st.markdown("---")
    st.caption("Built for deployment on Railway | Premium Streamlit UI")

if __name__ == "__main__":
    main()
