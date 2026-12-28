import streamlit as st


def load_report_css():

    st.markdown("""
    <style>

    /* =====================================================
       PAGE
    ===================================================== */

    .main{
        background:#F5F7FB;
    }

    .block-container{
        padding-top:2rem;
        padding-bottom:2rem;
        padding-left:2rem;
        padding-right:2rem;
    }

    /* =====================================================
       HEADER
    ===================================================== */

    .report-header{

        background:linear-gradient(90deg,#0F172A,#2563EB);

        color:white;

        padding:30px;

        border-radius:18px;

        margin-bottom:25px;

        box-shadow:0px 8px 20px rgba(0,0,0,0.15);

    }

    .report-header h1{

        margin-bottom:8px;

        font-size:40px;

        font-weight:700;

    }

    .report-header h4{

        margin-top:0px;

        color:#DBEAFE;

        font-weight:400;

    }

    /* =====================================================
       SECTION TITLES
    ===================================================== */

    .section-title{

        font-size:28px;

        font-weight:700;

        color:#1E3A8A;

        margin-top:30px;

        margin-bottom:18px;

    }

    /* =====================================================
       REPORT CARD
    ===================================================== */

    .report-card{

        background:white;

        border-radius:18px;

        padding:22px;

        margin-bottom:18px;

        box-shadow:0px 8px 18px rgba(0,0,0,0.08);

        border-left:8px solid #2563EB;

    }

    /* =====================================================
       EXECUTIVE CARD
    ===================================================== */

    .executive-card{

        background:#EFF6FF;

        border-left:8px solid #2563EB;

        border-radius:15px;

        padding:20px;

        margin-bottom:18px;

    }

    /* =====================================================
       SUCCESS CARD
    ===================================================== */

    .success-card{

        background:#DCFCE7;

        border-left:8px solid #16A34A;

        border-radius:15px;

        padding:18px;

        margin-bottom:15px;

    }

    /* =====================================================
       WARNING CARD
    ===================================================== */

    .warning-card{

        background:#FEF3C7;

        border-left:8px solid #F59E0B;

        border-radius:15px;

        padding:18px;

        margin-bottom:15px;

    }

    /* =====================================================
       DANGER CARD
    ===================================================== */

    .danger-card{

        background:#FEE2E2;

        border-left:8px solid #DC2626;

        border-radius:15px;

        padding:18px;

        margin-bottom:15px;

    }

    /* =====================================================
       METRICS
    ===================================================== */

    div[data-testid="metric-container"]{

        background:white;

        border-radius:15px;

        padding:18px;

        box-shadow:0px 6px 16px rgba(0,0,0,0.08);

    }

    /* =====================================================
       TABLES
    ===================================================== */

    .stDataFrame{

        border-radius:15px;

    }

    /* =====================================================
       BUTTONS
    ===================================================== */

    .stButton>button{

        background:#2563EB;

        color:white;

        border:none;

        border-radius:10px;

        font-weight:bold;

        padding:10px 20px;

    }

    .stButton>button:hover{

        background:#1D4ED8;

        color:white;

    }

    /* =====================================================
       SIDEBAR
    ===================================================== */

    section[data-testid="stSidebar"]{

        background:#0F172A;

    }

    section[data-testid="stSidebar"] *{

        color:white;

    }

    footer{

        visibility:hidden;

    }

    </style>
    """, unsafe_allow_html=True)