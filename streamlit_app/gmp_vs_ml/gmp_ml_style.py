import streamlit as st


def load_gmp_ml_css():

    st.markdown("""
    <style>

    /* ==========================================
       PAGE
    ========================================== */

    .block-container{

        padding-top:2rem;
        padding-left:2rem;
        padding-right:2rem;
        padding-bottom:2rem;

    }

    /* ==========================================
       SECTION TITLES
    ========================================== */

    .section-title{

        font-size:28px;

        font-weight:700;

        color:#1E3A8A;

        margin-top:20px;

        margin-bottom:15px;

    }

    /* ==========================================
       KPI CARDS
    ========================================== */

    div[data-testid="metric-container"]{

        background:white;

        border-radius:15px;

        padding:18px;

        box-shadow:0px 4px 15px rgba(0,0,0,.08);

    }

    /* ==========================================
       DATAFRAME
    ========================================== */

    .stDataFrame{

        border-radius:15px;

    }

    /* ==========================================
       BUTTON
    ========================================== */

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