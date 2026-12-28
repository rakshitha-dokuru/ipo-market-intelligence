import streamlit as st


def load_prediction_css():
    st.markdown(
        """
<style>

/* =====================================================
   MAIN APP
===================================================== */

.main{
    background:#F4F7FB;
}

/* =====================================================
   PADDING
===================================================== */

.block-container{
    padding-top:1.5rem;
    padding-bottom:2rem;
    padding-left:2rem;
    padding-right:2rem;
}

/* =====================================================
   TITLE
===================================================== */

.pred-title{

    font-size:42px;

    font-weight:800;

    color:#0F172A;

    margin-bottom:5px;

}

.pred-subtitle{

    font-size:18px;

    color:#64748B;

    margin-bottom:20px;

}

/* =====================================================
   GLASS HEADER
===================================================== */

.pred-header{

    background:linear-gradient(
        90deg,
        #1E3A8A,
        #2563EB
    );

    padding:30px;

    border-radius:20px;

    margin-bottom:25px;

    box-shadow:0 12px 30px rgba(0,0,0,0.12);

}

/* =====================================================
   EXECUTIVE CARDS
===================================================== */

.exec-card{

    background:white;

    border-radius:18px;

    padding:20px;

    box-shadow:0 8px 20px rgba(0,0,0,0.08);

    transition:0.3s;

    border-left:6px solid #2563EB;

    margin-bottom:20px;

}

.exec-card:hover{

    transform:translateY(-6px);

    box-shadow:0 15px 35px rgba(0,0,0,.12);

}

/* =====================================================
   SECTION TITLES
===================================================== */

.section-title{

    font-size:24px;

    font-weight:700;

    color:#1E3A8A;

    margin-top:20px;

    margin-bottom:20px;

}

/* =====================================================
   BUTTONS
===================================================== */

.stButton>button{

    width:100%;

    height:60px;

    background:linear-gradient(
        90deg,
        #2563EB,
        #1D4ED8
    );

    color:white;

    font-size:18px;

    font-weight:bold;

    border:none;

    border-radius:14px;

    transition:0.3s;

}

.stButton>button:hover{

    transform:scale(1.02);

    box-shadow:0 12px 25px rgba(37,99,235,.35);

}

/* =====================================================
   METRIC CARDS
===================================================== */

div[data-testid="metric-container"]{

    background:white;

    border-radius:16px;

    padding:18px;

    border:1px solid #E5E7EB;

    box-shadow:0 8px 20px rgba(0,0,0,.08);

}

/* =====================================================
   INPUT BOXES
===================================================== */

div[data-baseweb="input"]{

    border-radius:12px;

}

/* =====================================================
   SLIDER
===================================================== */

.stSlider{

    padding-top:10px;

}

/* =====================================================
   DATAFRAME
===================================================== */

.stDataFrame{

    border-radius:15px;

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

/* =====================================================
   HIDE FOOTER
===================================================== */

footer{

    visibility:hidden;

}

</style>
""",
        unsafe_allow_html=True,
    )