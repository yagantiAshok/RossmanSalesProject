import base64
import os
from datetime import date
from html import escape
from pathlib import Path

import requests
import streamlit as st

st.set_page_config(page_title="Nocturne | Sales intelligence", page_icon="◈", layout="wide")
ROOT = Path(__file__).resolve().parent
ENDPOINT = os.getenv("PREDICT_URL", "http://fastapi:8000/predict")

@st.cache_data
def scene():
    return base64.b64encode((ROOT / "nightfall.webp").read_bytes()).decode("ascii")

styles = (ROOT / "style.css").read_text(encoding="utf-8")
st.markdown("<style>" + styles.replace("SCENE_IMAGE", scene()) + "</style>", unsafe_allow_html=True)

st.markdown('''<header class="nav"><div class="brand"><span class="brand-icon">◈</span> NOCTURNE <span class="brand-divider">/</span> INTELLIGENCE</div><div class="live"><i></i> FORECAST ENGINE <span>ONLINE</span></div></header>
<section class="hero"><div class="hero-image"></div><div class="hero-shade"></div><div class="hero-content"><div class="eyebrow"><span>FIELD NOTES&nbsp; / &nbsp;RETAIL</span><b>01 — DAILY OUTLOOK</b></div><h1>See what<br>tomorrow <em>holds.</em></h1><p>One store. One day. A clearer signal in the noise.</p><div class="hero-foot"><span>ROSSMANN&nbsp; · &nbsp;STORE PERFORMANCE</span><span>50° 06' 55.2" N &nbsp; 8° 40' 55.8" E</span></div></div><div class="orb-label">LIVE<br>FORECAST</div></section>''', unsafe_allow_html=True)

forecast = st.session_state.get("forecast")
chart_value = forecast[2] if forecast else "—"
chart_label = f"STORE {forecast[0]} · {forecast[1]:%d %b %Y}" if forecast else "AWAITING YOUR FIRST FORECAST"
# A decorative animated curve indicates the forecasting view before a result is returned.
if forecast:
    headline = escape(chart_value)
    eyebrow = "MODEL PREDICTION"
else:
    headline = "Your next<br><em>big day.</em>"
    eyebrow = "A SIGNAL IS WAITING"

left, right = st.columns([1.18, .82], gap="large")
with left:
    st.markdown(f'''<section class="chart-panel"><div class="panel-top"><div><span class="micro">{eyebrow}</span><h2>{headline}</h2></div><div class="date-chip">◷ &nbsp;{chart_label}</div></div><div class="chart-wrap"><div class="chart-grid"><span>HIGH</span><span>MEDIUM</span><span>LOW</span></div><svg class="chart" viewBox="0 0 760 230" preserveAspectRatio="none" aria-label="Animated illustrative sales trend"><defs><linearGradient id="area" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#84f4d3" stop-opacity=".30"/><stop offset="1" stop-color="#84f4d3" stop-opacity="0"/></linearGradient><linearGradient id="line" x1="0" x2="1"><stop stop-color="#d6fff0"/><stop offset="1" stop-color="#67e8cf"/></linearGradient></defs><path class="area" d="M0 188 C48 180 66 152 118 163 S196 194 244 139 S319 122 365 143 S432 155 478 97 S558 111 604 78 S686 87 760 18 V230 H0Z"/><path class="line" d="M0 188 C48 180 66 152 118 163 S196 194 244 139 S319 122 365 143 S432 155 478 97 S558 111 604 78 S686 87 760 18"/><circle class="pulse" cx="760" cy="18" r="5"/></svg><div class="chart-days"><span>MON</span><span>TUE</span><span>WED</span><span>THU</span><span>FRI</span><span>SAT</span><span>SUN</span></div></div><div class="chart-caption"><span><i></i> SALES MOMENTUM</span><span>ILLUSTRATIVE WEEKLY PATTERN</span></div></section>''', unsafe_allow_html=True)
    st.markdown('''<div class="metric-row"><div class="metric"><span>01 / THE SIGNAL</span><strong>People</strong><small>Customer traffic</small></div><div class="metric"><span>02 / THE MOMENT</span><strong>Timing</strong><small>Day & seasonality</small></div><div class="metric"><span>03 / THE LIFT</span><strong>Demand</strong><small>Promotion & holidays</small></div></div>''', unsafe_allow_html=True)
with right:
    st.markdown('<div class="control-heading"><span class="micro">TUNE THE OUTLOOK</span><span class="step">01 <i>/</i> 03</span><h2>Shape the day.</h2><p>Adjust store conditions to reveal the sales forecast.</p></div>', unsafe_allow_html=True)
    with st.form("sales_form"):
        store_col, customers_col = st.columns(2)
        store = store_col.number_input("STORE", min_value=1, step=1, value=1)
        customers = customers_col.number_input("CUSTOMERS", min_value=0, step=1, value=1)
        day = st.date_input("FORECAST DATE", value=date(2016, 6, 15), min_value=date(2011, 1, 1), max_value=date(2016, 12, 31), format="DD/MM/YYYY")
        opened = st.selectbox("STORE STATUS", ["Open", "Closed"])
        a,b = st.columns(2)
        promotion = a.selectbox("PROMOTION", ["No", "Yes"])
        state_holiday = b.selectbox("STATE HOLIDAY", ["No", "Yes"])
        school_holiday = st.selectbox("SCHOOL HOLIDAY", ["No", "Yes"])
        submitted = st.form_submit_button("REVEAL FORECAST     ↗", type="primary", use_container_width=True)

if submitted:
    payload = {"Store":store,"DayOfWeek":day.isoweekday(),"Customers":customers,"Open":int(opened=="Open"),"Promo":int(promotion=="Yes"),"StateHoliday":int(state_holiday=="Yes"),"SchoolHoliday":int(school_holiday=="Yes"),"year":day.year,"month":day.month,"date":day.day}
    try:
        with st.spinner("Reading the signal…"):
            response=requests.post(ENDPOINT,json=payload,timeout=(4,30)); response.raise_for_status()
            prediction=response.json()["prediction"]
            if prediction is None: raise ValueError("Empty prediction")
            if isinstance(prediction,list) and len(prediction)==1: prediction=prediction[0]
            st.session_state.forecast=(store,day,f"{prediction:,.2f}" if isinstance(prediction,(int,float)) else str(prediction))
        st.rerun()
    except requests.Timeout: st.error("The forecast timed out. Try again.")
    except requests.HTTPError as exc: st.error(f"Forecast service returned HTTP {exc.response.status_code}.")
    except requests.ConnectionError: st.error("Cannot reach the forecast service. Check FastAPI and PREDICT_URL.")
    except (ValueError,KeyError,TypeError): st.error("The service response did not contain a readable prediction.")
    except requests.RequestException: st.error("The prediction request failed. Check the service URL and try again.")

if forecast:
    st.markdown(f'<div class="result-strip"><span>FORECAST LOCKED IN</span><strong>{escape(chart_value)}</strong><small>STORE {forecast[0]} &nbsp;·&nbsp; {forecast[1]:%A, %d %B %Y}</small><b>✦ &nbsp; MODEL OUTPUT</b></div>', unsafe_allow_html=True)

st.markdown('<footer class="footer"><span>NOCTURNE &nbsp; / &nbsp; RETAIL INTELLIGENCE</span><span>BUILT TO FIND THE SIGNAL.</span></footer>', unsafe_allow_html=True)
