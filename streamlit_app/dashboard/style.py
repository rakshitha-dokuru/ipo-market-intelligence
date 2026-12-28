import streamlit as st


def load_css():
    st.markdown("""
    <style>

    /* --------------------------
       MAIN APP
    ---------------------------*/

    .main{
        background-color:#F4F7FB;
    }

    .block-container{
        padding-top:2rem;
        padding-bottom:2rem;
        padding-left:2rem;
        padding-right:2rem;
    }

    /* --------------------------
       TITLES
    ---------------------------*/

    h1{
        color:#0F172A;
        font-weight:700;
    }

    h2{
        color:#1E3A8A;
        font-weight:700;
    }

    h3{
        color:#2563EB;
    }

    /* --------------------------
       METRIC CARDS
    ---------------------------*/

    div[data-testid="metric-container"]{

        background:white;

        border:1px solid #E5E7EB;

        border-radius:16px;

        padding:20px;

        box-shadow:0px 6px 18px rgba(0,0,0,0.08);

        transition:0.3s;

    }

    div[data-testid="metric-container"]:hover{

        transform:translateY(-4px);

        box-shadow:0px 12px 24px rgba(0,0,0,0.12);

    }

    /* --------------------------
       INFO BOXES
    ---------------------------*/

    div[data-testid="stAlert"]{

        border-radius:15px;

    }

    /* --------------------------
       TABLES
    ---------------------------*/

    .stDataFrame{

        border-radius:12px;

        overflow:hidden;

    }

    /* --------------------------
       SIDEBAR
    ---------------------------*/

    section[data-testid="stSidebar"]{

        background:#0F172A;

    }

    section[data-testid="stSidebar"] *{

        color:white;

    }

    /* --------------------------
       BUTTONS
    ---------------------------*/

    .stButton>button{

        background:#2563EB;

        color:white;

        border-radius:10px;

        border:none;

        padding:10px 20px;

        font-weight:bold;

    }

    .stButton>button:hover{

        background:#1D4ED8;

        color:white;

    }

    /* --------------------------
       FOOTER
    ---------------------------*/

    footer{

        visibility:hidden;

    }

    </style>
    """, unsafe_allow_html=True)