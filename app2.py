import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="EduRisk Analytics - Lab 02",
    page_icon="🎓",
    layout="wide"
)

PAGE_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;800&display=swap');

[data-testid="stAppViewContainer"],
.stApp {
  background: linear-gradient(rgba(255,255,255,.025) 1px, transparent 1px),
              linear-gradient(90deg, rgba(255,255,255,.025) 1px, transparent 1px),
              radial-gradient(1200px 720px at 6% -20%, rgba(124,92,255,.40), transparent 62%),
              radial-gradient(1000px 620px at 107% -8%, rgba(34,211,238,.24), transparent 58%),
              radial-gradient(900px 820px at 55% 128%, rgba(255,122,182,.15), transparent 62%),
              #060a12 !important;
  background-size: 56px 56px, 56px 56px, auto, auto, auto, auto !important;
  background-attachment: fixed !important;
  color-scheme: dark;
  font-family: "Outfit", "Segoe UI", system-ui, -apple-system, sans-serif;
}
[data-testid="stSidebar"] {
  font-family: "Outfit", "Segoe UI", system-ui, -apple-system, sans-serif;
  background: linear-gradient(180deg, rgba(11,16,30,.97), rgba(6,10,18,.99)) !important;
  border-right: 1px solid rgba(255,255,255,.08) !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #cfdcf1 !important; }
[data-testid="stMainBlockContainer"] { max-width: 1360px; margin: 0 auto; padding-top: 1.4rem !important; padding-bottom: 3rem !important; }
[data-testid="stDecoration"] { display: none !important; }
[data-testid="stAppDeployButton"], [data-testid="stMainMenu"], #MainMenu { display: none !important; }
[data-testid="stExpandSidebarButton"] {
  background: rgba(255, 255, 255, .06) !important;
  border: 1px solid rgba(255, 255, 255, .14) !important;
  border-radius: 12px !important;
  box-shadow: 0 6px 18px rgba(0, 0, 0, .4) !important;
}
[data-testid="stExpandSidebarButton"] button { background: transparent !important; }
[data-testid="stSidebarCollapseButton"] button {
  background: rgba(255, 255, 255, .06) !important;
  border: 1px solid rgba(255, 255, 255, .12) !important;
  border-radius: 12px !important;
}
[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="stExpandSidebarButton"]:hover {
  background: rgba(34, 211, 238, .18) !important;
  border-color: rgba(103, 232, 249, .5) !important;
}
[data-testid="stHeader"], .stAppHeader {
  background: transparent !important;
  backdrop-filter: none !important;
  -webkit-backdrop-filter: none !important;
}
.stApp, .stApp *:not([data-testid="stIconMaterial"]) { font-family: "Outfit", "Segoe UI", system-ui, -apple-system, sans-serif !important; }

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: linear-gradient(180deg, #7c5cff, #22d3ee); border-radius: 99px; border: 2px solid transparent; background-clip: padding-box; }
::selection { background: rgba(34,211,238,.35); color: #fff; }

h1 { font-size: 2.55rem !important; font-weight: 800 !important; letter-spacing: -0.03em; color: #f3f8ff !important; }
h1::after {
  content: ""; display: block; width: 108px; height: 5px; margin-top: 14px; border-radius: 99px;
  background: linear-gradient(90deg, #7c5cff, #22d3ee); box-shadow: 0 0 18px rgba(34,211,238,.65);
}
h2 { color: #eef4ff !important; font-weight: 700 !important; }
h3 { color: #e6eeff !important; font-weight: 700 !important; }
[data-testid="stHeaderActionElements"] { opacity: 0 !important; transition: opacity .2s ease; }
h3:hover [data-testid="stHeaderActionElements"] { opacity: 1 !important; }
[data-testid="stMarkdownContainer"] p { line-height: 1.75; }

[data-testid="stSidebar"] h1 {
  font-size: 1.5rem !important; letter-spacing: -0.02em;
  background: linear-gradient(90deg, #b3c6ff, #67e8f9);
  -webkit-background-clip: text; background-clip: text; color: transparent !important;
}
[data-testid="stSidebar"] h1::after { display: none !important; }

[data-testid="stWidgetLabel"] p { color: #9fb2cd !important; font-weight: 600 !important; letter-spacing: .04em; font-size: .95rem; }
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p { color: #8ea3c0 !important; font-size: .82rem !important; letter-spacing: .16em !important; text-transform: uppercase; }

[data-testid="stSidebar"] [data-testid="stRadioGroup"] { gap: 8px !important; }
[data-testid="stRadioOption"] {
  border: 1px solid rgba(255,255,255,.07) !important;
  background: rgba(255,255,255,.03) !important;
  border-radius: 13px !important;
  padding: 9px 15px !important;
  transition: all .18s ease !important;
}
[data-testid="stRadioOption"]:hover {
  background: rgba(255,255,255,.07) !important;
  border-color: rgba(103,232,249,.45) !important;
  transform: translateX(4px);
}
[data-testid="stRadioOption"][data-selected="true"] {
  background: linear-gradient(90deg, rgba(124,92,255,.50), rgba(34,211,238,.16)) !important;
  border-color: rgba(103,232,249,.55) !important;
  box-shadow: 0 0 24px rgba(34,211,238,.22);
}
[data-testid="stRadioOption"] > div > div:first-of-type { filter: hue-rotate(178deg) saturate(1.1) !important; }
[data-testid="stRadioOption"] p { color: #e9f0fb !important; font-weight: 500 !important; letter-spacing: 0 !important; font-size: .98rem !important; text-transform: none !important; }
[data-testid="stRadioOption"][data-selected="true"] p { color: #ffffff !important; font-weight: 700 !important; }

[data-baseweb="select"] {
  background-color: rgba(255,255,255,.05) !important;
  border-color: rgba(255,255,255,.14) !important;
  border-radius: 13px !important;
}
[data-baseweb="select"]:hover { border-color: rgba(103,232,249,.5) !important; }
[data-baseweb="select"] * { color: #e9f0fb !important; }
[data-baseweb="popover"], [data-baseweb="menu"], div[role="listbox"] {
  background: #0b1220 !important;
  border: 1px solid rgba(255,255,255,.12) !important;
  border-radius: 14px !important;
  box-shadow: 0 26px 60px rgba(0,0,0,.6) !important;
}
div[role="option"], li[role="option"] { color: #dfe8f7 !important; border-radius: 9px !important; }
div[role="option"]:hover, li[role="option"]:hover, div[role="option"][aria-selected="true"] { background: rgba(124,92,255,.42) !important; }

[data-testid="stSlider"] [role="group"] > div > div:first-child {
  background: linear-gradient(90deg, rgba(124,92,255,.55), rgba(34,211,238,.55)) !important;
  border-radius: 99px !important;
}
[data-testid="stSlider"] [role="group"] > div > div:nth-child(2) {
  filter: none !important;
  background: radial-gradient(circle at 34% 30%, #8ff3ff, #22d3ee 55%, #6d5df6) !important;
  box-shadow: 0 0 15px rgba(34, 211, 238, .8) !important;
  width: 18px !important;
  height: 18px !important;
}
[data-testid="stSliderThumbValue"] p,
[data-testid="stSliderThumbValue"] { color: #67e8f9 !important; font-weight: 700 !important; }
[data-testid="stSliderTickBar"] p { color: #64789a !important; }

[data-testid="stCheckbox"] label > div:first-of-type { filter: hue-rotate(178deg) !important; }
[data-testid="stCheckbox"] label { gap: 10px !important; }

[data-testid="stForm"] {
  background: rgba(255,255,255,.035);
  border: 1px solid rgba(255,255,255,.08);
  border-radius: 20px;
  padding: 12px 20px 20px;
}
[data-baseweb="base-input"] { background: rgba(255,255,255,.05) !important; border-radius: 12px !important; }
[data-baseweb="base-input"]:focus { box-shadow: 0 0 0 3px rgba(34,211,238,.3) !important; border-color: #22d3ee !important; }
html .stApp code, html .stApp pre, html .stApp p code, html .stApp li code {
  background: rgba(34, 211, 238, .13) !important;
  color: #67e8f9 !important;
  border: 1px solid rgba(34, 211, 238, .22) !important;
  border-radius: 7px;
  padding: 1px 7px;
  font-family: ui-monospace, Consolas, "JetBrains Mono", monospace !important;
}

[data-testid="stMainBlockContainer"] { animation: mkFade .55s cubic-bezier(.2, .7, .3, 1) both; }
@keyframes mkFade { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: none; } }
[data-testid="stRadioOption"][data-selected="true"] { animation: mkPulse 2.6s ease-in-out infinite; }
@keyframes mkPulse { 50% { box-shadow: 0 0 34px rgba(34, 211, 238, .42); } }

[data-testid="stMetric"] {
  position: relative;
  background: linear-gradient(160deg, rgba(255,255,255,.075), rgba(255,255,255,.02));
  border: 1px solid rgba(255,255,255,.09);
  border-radius: 18px;
  padding: 20px 22px;
  height: 100%;
  transition: transform .2s ease, box-shadow .2s ease, border-color .2s ease;
}
[data-testid="stMetric"]::before {
  content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 4px;
  border-radius: 18px 0 0 18px; background: var(--mk, #22d3ee);
  box-shadow: 0 0 16px var(--mk, #22d3ee);
}
[data-testid="stMetric"]:hover {
  transform: translateY(-4px);
  border-color: rgba(103,232,249,.35);
  box-shadow: 0 22px 46px rgba(0,0,0,.45);
}
[data-testid="stMetricLabel"] p { color: #7f93b3 !important; font-size: .72rem !important; letter-spacing: .18em !important; text-transform: uppercase !important; font-weight: 700 !important; }
[data-testid="stMetricValue"] p { color: #f4f8ff !important; font-size: 2.35rem !important; font-weight: 800 !important; letter-spacing: -.02em !important; }
[data-testid="stColumn"]:nth-child(1) [data-testid="stMetric"] { --mk: #7c5cff; }
[data-testid="stColumn"]:nth-child(2) [data-testid="stMetric"] { --mk: #22d3ee; }
[data-testid="stColumn"]:nth-child(3) [data-testid="stMetric"] { --mk: #2fe08b; }
[data-testid="stColumn"]:nth-child(4) [data-testid="stMetric"] { --mk: #ff5f7e; }

[data-testid="stVegaLiteChart"] {
  background: linear-gradient(160deg, rgba(255,255,255,.06), rgba(255,255,255,.015));
  border: 1px solid rgba(255,255,255,.09);
  border-radius: 18px;
  padding: 16px 16px 8px;
  transition: transform .2s ease, border-color .2s ease, box-shadow .2s ease;
}
[data-testid="stVegaLiteChart"]:hover { transform: translateY(-3px); border-color: rgba(103,232,249,.4); box-shadow: 0 22px 48px rgba(0,0,0,.45); }
[data-testid="stVegaLiteChart"] svg.marks { background-color: transparent !important; }
[data-testid="stVegaLiteChart"] .mark-rect path { fill: #22d3ee !important; }
[data-testid="stVegaLiteChart"] .mark-rect path:hover { fill: #7c5cff !important; }

[data-testid="stDataFrameResizable"] {
  border-radius: 16px !important;
  border-color: rgba(255,255,255,.10) !important;
  box-shadow: 0 20px 46px rgba(0,0,0,.4);
}
.stDataFrameGlideDataEditor {
  --gdg-accent-color: #22d3ee !important;
  --gdg-accent-light: rgba(34,211,238,.16) !important;
  --gdg-bg-cell: #0c111c !important;
  --gdg-bg-cell-medium: #0c111c !important;
  --gdg-bg-header: rgba(19,25,44,1) !important;
  --gdg-bg-group-header: rgba(19,25,44,1) !important;
  --gdg-bg-header-hovered: #1b2440 !important;
  --gdg-bg-header-has-focus: #1b2440 !important;
  --gdg-border-color: rgba(255,255,255,.07) !important;
  --gdg-horizontal-border-color: rgba(255,255,255,.06) !important;
  --gdg-text-header: rgba(250,250,250,.82) !important;
  --gdg-search-result: rgba(34,211,238,.18) !important;
  --gdg-resize-indicator-color: #22d3ee !important;
  --gdg-link-color: #67e8f9 !important;
}

[data-testid="stAlertContainer"] {
  background: rgba(255,255,255,.05) !important;
  border: 1px solid rgba(255,255,255,.10) !important;
  border-left-width: 4px !important;
  border-radius: 16px !important;
  backdrop-filter: blur(8px);
}
[data-testid="stAlert"] p { color: #e9f0fb !important; font-weight: 500; }
[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) [data-testid="stAlertContainer"] { border-left-color: #2fe08b !important; background: rgba(47,224,139,.10) !important; box-shadow: 0 0 34px rgba(47,224,139,.15); }
[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) [data-testid="stAlertContainer"] { border-left-color: #ffb020 !important; background: rgba(255,176,32,.10) !important; box-shadow: 0 0 34px rgba(255,176,32,.15); }
[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) [data-testid="stAlertContainer"] { border-left-color: #ff5f7e !important; background: rgba(255,95,126,.10) !important; box-shadow: 0 0 34px rgba(255,95,126,.17); }
[data-testid="stAlert"]:has([data-testid="stAlertContentInfo"]) [data-testid="stAlertContainer"] { border-left-color: #22d3ee !important; background: rgba(34,211,238,.10) !important; box-shadow: 0 0 34px rgba(34,211,238,.15); }

button[data-testid="stBaseButton-secondary"],
button[data-testid="stBaseButton-secondaryFormSubmit"] {
  background-image: linear-gradient(100deg, #7c5cff, #22d3ee) !important;
  background-color: transparent !important;
  color: #04121f !important;
  font-weight: 700 !important;
  letter-spacing: .03em;
  border: none !important;
  border-radius: 13px !important;
  padding: 11px 24px !important;
  transition: transform .18s ease, box-shadow .18s ease, filter .18s ease !important;
}
button[data-testid="stBaseButton-secondary"] p,
button[data-testid="stBaseButton-secondaryFormSubmit"] p { color: #04121f !important; font-weight: 700 !important; }
button[data-testid="stBaseButton-secondary"]:hover,
button[data-testid="stBaseButton-secondaryFormSubmit"]:hover {
  transform: translateY(-2px);
  filter: brightness(1.1);
  box-shadow: 0 14px 32px rgba(34,211,238,.38);
  color: #04121f !important;
}
button[data-testid="stBaseButton-secondary"]:hover p,
button[data-testid="stBaseButton-secondaryFormSubmit"]:hover p { color: #04121f !important; }
</style>
"""

st.markdown(PAGE_CSS, unsafe_allow_html=True)


student_df = pd.DataFrame({
    "Student Name": ["Dara", "Sophea", "Vuthy", "Malis", "Rithy", "Sreyneang", "Chan", "Bopha"],
    "Course": ["Python", "Statistics", "Python", "Database", "Web App", "Database", "Python", "Statistics"],
    "Score": [85, 68, 45, 92, 58, 91, 72, 62],
    "Attendance": [90, 75, 50, 95, 60, 94, 80, 88],
    "Study Hours": [12, 8, 3, 15, 5, 14, 9, 7]
})

def get_risk_level(score, attendance):
    if score < 60 or attendance < 60:
        return "High Risk"
    elif score < 75 or attendance < 75:
        return "Medium Risk"
    else:
        return "Low Risk"

student_df["Risk Level"] = student_df.apply(
    lambda row: get_risk_level(row["Score"], row["Attendance"]),
    axis=1
)

with st.sidebar:
    st.title("EduRisk Menu")
    selected_page = st.radio(
        "Select Page",
        ["Home", "Dashboard", "Student Data", "Risk Checker", "About"]
    )

if selected_page == "Home":
    st.title("🎓 EduRisk Analytics")
    st.subheader("Interactive Student Risk Monitoring Dashboard")
    st.write("Welcome to Lab 02.")
    st.write("In this lab, you will use Streamlit widgets to explore student performance data.")
    st.success("Lab 02 app is running successfully!")

elif selected_page == "Dashboard":
    st.title("Interactive Dashboard")

    st.write("Use the filters below to explore student performance.")

    selected_course = st.selectbox(
        "Select Course",
        ["All"] + list(student_df["Course"].unique())
    )

    selected_risk = st.selectbox(
        "Select Risk Level",
        ["All", "Low Risk", "Medium Risk", "High Risk"]
    )

    min_attendance = st.slider(
        "Minimum Attendance",
        0,
        100,
        0
    )

    min_score = st.slider(
        "Minimum Score",
        0,
        100,
        0
    )

    filtered_df = student_df.copy()

    if selected_course != "All":
        filtered_df = filtered_df[filtered_df["Course"] == selected_course]

    if selected_risk != "All":
        filtered_df = filtered_df[filtered_df["Risk Level"] == selected_risk]

    filtered_df = filtered_df[
        filtered_df["Attendance"] >= min_attendance
    ]

    filtered_df = filtered_df[
        filtered_df["Score"] >= min_score
    ]

    total_students = len(filtered_df)

    if len(filtered_df) > 0:
        average_score = filtered_df["Score"].mean()
        average_attendance = filtered_df["Attendance"].mean()
    else:
        average_score = 0
        average_attendance = 0

    high_risk_students = filtered_df[
        filtered_df["Risk Level"] == "High Risk"
    ].shape[0]

    st.subheader("Dashboard Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Students", total_students)

    with col2:
        st.metric("Average Score", round(average_score, 2))

    with col3:
        st.metric("Average Attendance", f"{round(average_attendance, 2)}%")

    with col4:
        st.metric("High Risk", high_risk_students)

    show_data = st.checkbox("Show Filtered Dataset", True)

    if show_data:
        st.subheader("Filtered Student Dataset")
        st.dataframe(filtered_df)

        csv = filtered_df.to_csv(index=False)

        st.download_button(
            label="Download Filtered Data",
            data=csv,
            file_name="filtered_student_data.csv",
            mime="text/csv"
        )
    else:
        st.info("Filtered dataset is hidden.")

    st.subheader("Charts")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.write("Student Scores")

        if len(filtered_df) > 0:
            score_chart = filtered_df.set_index("Student Name")["Score"]
            st.bar_chart(score_chart)
        else:
            st.warning("No data available for score chart.")

    with chart_col2:
        st.write("Risk Level Count")

        if len(filtered_df) > 0:
            risk_count = filtered_df["Risk Level"].value_counts()
            st.bar_chart(risk_count)
        else:
            st.warning("No data available for risk chart.")

elif selected_page == "Student Data":
    st.title("Student Data")

    total_students = len(student_df)
    average_score = student_df["Score"].mean()
    average_attendance = student_df["Attendance"].mean()
    high_risk_students = student_df[
        student_df["Risk Level"] == "High Risk"
    ].shape[0]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Students", total_students)

    with col2:
        st.metric("Average Score", round(average_score, 2))

    with col3:
        st.metric("Average Attendance", f"{round(average_attendance, 2)}%")

    with col4:
        st.metric("High Risk Students", high_risk_students)

    st.subheader("Full Student Dataset")
    st.dataframe(student_df)

elif selected_page == "Risk Checker":
    st.title("Single Student Risk Checker")

    with st.form("risk_checker_form"):
        input_name = st.text_input("Student Name")
        input_score = st.number_input("Score", 0, 100, 50)
        input_attendance = st.number_input("Attendance", 0, 100, 50)
        submitted = st.form_submit_button("Check Risk")

    if submitted:
        risk_result = get_risk_level(input_score, input_attendance)

        st.write("Student Name:", input_name)
        st.write("Score:", input_score)
        st.write("Attendance:", input_attendance)

        if risk_result == "Low Risk":
            st.success("Risk Level: Low Risk")
        elif risk_result == "Medium Risk":
            st.warning("Risk Level: Medium Risk")
        else:
            st.error("Risk Level: High Risk")

else:
    st.title("About")
    st.write("This app is part of Lab 02.")
    st.write("Course: Web App Development for Data Science")
    st.write("Project Theme: EduRisk Analytics")
    st.write("Topic: Streamlit Interactive Dashboard")
    st.info("Ethics Reminder: Risk prediction should support students, not punish them.")