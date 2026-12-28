import streamlit as st


def load_recommendation_css():

    st.markdown("""
    <style>

    /* ===========================================
       PAGE
    =========================================== */

    .main{

        background:#F4F7FB;

    }

    .block-container{

        padding-top:2rem;
        padding-bottom:2rem;
        padding-left:2rem;
        padding-right:2rem;

    }

    /* ===========================================
       SECTION TITLES
    =========================================== */

    .section-title{

        font-size:28px;

        font-weight:700;

        color:#1E3A8A;

        margin-top:25px;

        margin-bottom:15px;

    }

    /* ===========================================
       EXECUTIVE CARDS
    =========================================== */

    .recommend-card{

        background:white;

        border-radius:18px;

        padding:20px;

        box-shadow:0px 6px 18px rgba(0,0,0,0.08);

        border-left:8px solid #2563EB;

        margin-bottom:15px;

    }

    /* ===========================================
       SCORE CARD
    =========================================== */

    .score-card{

        background:linear-gradient(90deg,#2563EB,#1E40AF);

        color:white;

        padding:25px;

        border-radius:18px;

        text-align:center;

        font-size:20px;

        font-weight:700;

        box-shadow:0px 8px 20px rgba(0,0,0,0.15);

    }

    .score-number{

        font-size:56px;

        font-weight:800;

        margin-top:10px;

    }

    /* ===========================================
       BUY CARD
    =========================================== */

    .buy-card{

        background:#DCFCE7;

        border-left:8px solid #16A34A;

        border-radius:15px;

        padding:18px;

    }

    /* ===========================================
       WATCH CARD
    =========================================== */

    .watch-card{

        background:#FEF3C7;

        border-left:8px solid #F59E0B;

        border-radius:15px;

        padding:18px;

    }

    /* ===========================================
       AVOID CARD
    =========================================== */

    .avoid-card{

        background:#FEE2E2;

        border-left:8px solid #DC2626;

        border-radius:15px;

        padding:18px;

    }

    /* ===========================================
       RISK CARDS
    =========================================== */

    .risk-low{

        background:#DCFCE7;

        padding:18px;

        border-radius:15px;

        text-align:center;

    }

    .risk-medium{

        background:#FEF3C7;

        padding:18px;

        border-radius:15px;

        text-align:center;

    }

    .risk-high{

        background:#FEE2E2;

        padding:18px;

        border-radius:15px;

        text-align:center;

    }

    /* ===========================================
       METRICS
    =========================================== */

    div[data-testid="metric-container"]{

        background:white;

        border-radius:15px;

        padding:18px;

        box-shadow:0px 6px 15px rgba(0,0,0,0.08);

    }

    /* ===========================================
       BUTTONS
    =========================================== */

    .stButton>button{

        background:#2563EB;

        color:white;

        border-radius:10px;

        border:none;

        font-weight:bold;

    }

    .stButton>button:hover{

        background:#1D4ED8;

        color:white;

    }

    /* ===========================================
       SIDEBAR
    =========================================== */

    section[data-testid="stSidebar"]{

        background:#0F172A;

    }

    section[data-testid="stSidebar"] *{

        color:white;

    }

    /* ===========================================
       TABLES
    =========================================== */

    .stDataFrame{

        border-radius:15px;

    }

    /* ===========================================
       FOOTER
    =========================================== */

    footer{

        visibility:hidden;

    }

    </style>
    """, unsafe_allow_html=True)