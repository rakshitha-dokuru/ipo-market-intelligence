import streamlit as st


def load_model_performance_css():

    st.markdown("""
    <style>

    /* ===================================================
       PAGE
    =================================================== */

    .main{

        background:#F5F7FB;

    }

    .block-container{

        padding-top:2rem;
        padding-bottom:2rem;
        padding-left:2rem;
        padding-right:2rem;

    }

    /* ===================================================
       TITLES
    =================================================== */

    .section-title{

        font-size:28px;

        font-weight:700;

        color:#1E3A8A;

        margin-top:25px;

        margin-bottom:20px;

    }

    /* ===================================================
       EXECUTIVE CARD
    =================================================== */

    .executive-card{

        background:white;

        border-radius:18px;

        padding:22px;

        box-shadow:0px 8px 18px rgba(0,0,0,0.08);

        border-left:8px solid #2563EB;

        margin-bottom:18px;

    }

    /* ===================================================
       KPI CARD
    =================================================== */

    .kpi-card{

        background:linear-gradient(
            90deg,
            #2563EB,
            #1E40AF
        );

        color:white;

        padding:25px;

        border-radius:18px;

        text-align:center;

        box-shadow:0px 8px 18px rgba(0,0,0,0.15);

    }

    .kpi-title{

        font-size:18px;

        font-weight:600;

    }

    .kpi-value{

        font-size:48px;

        font-weight:800;

        margin-top:8px;

    }

    /* ===================================================
       METRICS
    =================================================== */

    div[data-testid="metric-container"]{

        background:white;

        padding:18px;

        border-radius:15px;

        box-shadow:0px 5px 15px rgba(0,0,0,0.08);

    }

    /* ===================================================
       TABLE
    =================================================== */

    .stDataFrame{

        border-radius:15px;

    }

    /* ===================================================
       SIDEBAR
    =================================================== */

    section[data-testid="stSidebar"]{

        background:#0F172A;

    }

    section[data-testid="stSidebar"] *{

        color:white;

    }

    /* ===================================================
       BUTTON
    =================================================== */

    .stButton>button{

        background:#2563EB;

        color:white;

        border:none;

        border-radius:10px;

        font-weight:bold;

    }

    .stButton>button:hover{

        background:#1D4ED8;

        color:white;

    }

    footer{

        visibility:hidden;

    }

    </style>
    """, unsafe_allow_html=True)