import streamlit as st


def load_explainability_css():

    st.markdown("""
<style>

/* =====================================================
MAIN
===================================================== */

.main{
    background:#F5F7FC;
}

.block-container{
    padding-top:1.5rem;
    padding-left:2rem;
    padding-right:2rem;
    padding-bottom:2rem;
}

/* =====================================================
HEADER
===================================================== */

.exp-header{

    background:linear-gradient(
        90deg,
        #312E81,
        #2563EB
    );

    padding:30px;

    border-radius:20px;

    margin-bottom:25px;

    box-shadow:0px 10px 30px rgba(0,0,0,.15);

}

/* =====================================================
SECTION TITLE
===================================================== */

.section-title{

    font-size:26px;

    font-weight:700;

    color:#1E3A8A;

    margin-top:20px;

    margin-bottom:20px;

}

/* =====================================================
CARDS
===================================================== */

.exp-card{

    background:white;

    border-radius:18px;

    padding:20px;

    border-left:6px solid #7C3AED;

    box-shadow:0 8px 20px rgba(0,0,0,.08);

    margin-bottom:20px;

    transition:0.3s;

}

.exp-card:hover{

    transform:translateY(-4px);

    box-shadow:0 15px 35px rgba(0,0,0,.12);

}

/* =====================================================
METRIC
===================================================== */

div[data-testid="metric-container"]{

    background:white;

    border-radius:16px;

    padding:18px;

    border:1px solid #E5E7EB;

    box-shadow:0 8px 20px rgba(0,0,0,.08);

}

/* =====================================================
BUTTON
===================================================== */

.stButton>button{

    width:100%;

    background:linear-gradient(
        90deg,
        #7C3AED,
        #2563EB
    );

    color:white;

    font-size:17px;

    font-weight:bold;

    border:none;

    border-radius:12px;

    height:55px;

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
FOOTER
===================================================== */

footer{

    visibility:hidden;

}

</style>
""", unsafe_allow_html=True)