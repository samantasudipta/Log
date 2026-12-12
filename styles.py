
def load_css():
    return """
    <style>

    /* ===== PATTERNED BACKGROUND ===== */

    .stApp {
        background-color: #595556 !important;
        background-image:
            radial-gradient(
                circle at 12% 18%,
                rgba(200, 244, 90, 0.09) 0%,
                transparent 25%
            ),
            radial-gradient(
                circle at 88% 80%,
                rgba(112, 71, 215, 0.20) 0%,
                transparent 30%
            ),
            radial-gradient(
                rgba(255, 255, 255, 0.10) 0.8px,
                transparent 0.8px
            ) !important;
        background-size: auto, auto, 22px 22px !important;
        background-attachment: fixed;
        color: #E9E6DE;
    }

    .block-container {
        max-width: 1350px;
        padding: 2.5rem 3rem;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    #MainMenu, footer {
        visibility: hidden;
    }

    /* ===== BRANDING ===== */

    .main-heading {
        color: #F5F1E9;
        font-size: 76px;
        font-weight: 900;
        line-height: 1;
        letter-spacing: -4px;
    }

    .main-heading span {
        color: #C8F45A;
    }

    .sub-heading {
        color: #E9E6DE;
        font-size: 17px;
        line-height: 1.7;
    }

    .brand-label {
        color: #C8F45A;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 3px;
    }

    /* ===== LOGIN CARD ===== */

    .st-key-login_card {
        background: #EAE5F2 !important;
        padding: 38px !important;
        border-radius: 26px !important;
        border: 2px solid rgba(255,255,255,0.95) !important;
        box-shadow:
            0 25px 60px rgba(0,0,0,0.30),
            0 0 0 5px rgba(200,244,90,0.10) !important;
    }

    .st-key-login_card .login-title {
        color: #493477 !important;
        font-size: 38px;
        font-weight: 900;
        letter-spacing: -1.5px;
    }

    .login-description {
        color: #77717E;
        font-size: 14px;
        line-height: 1.6;
    }

    /* ===== INPUT FIELDS ===== */

    .stTextInput label {
        color: #403749 !important;
        font-weight: 700 !important;
    }

    /* Darker lavender textboxes */

    .stTextInput input {
        background-color: #E3D9EF !important;
        color: #29232F !important;
        border: 1.5px solid #C5B5D9 !important;
        border-radius: 11px !important;
        min-height: 48px !important;
    }

    .stTextInput input:focus {
        background-color: #E3D9EF !important;
        border-color: #7047D7 !important;
        box-shadow: 0 0 0 2px #7047D733 !important;
    }

    .stTextInput input::placeholder {
        color: #81758F !important;
        opacity: 1 !important;
    }

    .st-key-login_card .stTextInput label {
        color: #29232F !important;
        font-weight: 800 !important;
    }

    /* ===== BUTTONS ===== */

    .stFormSubmitButton > button,
    .stButton > button {
        background-color: #7047D7 !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        min-height: 47px;
        font-weight: 800 !important;
        transition: all 0.2s ease;
    }

    .stFormSubmitButton > button:hover,
    .stButton > button:hover {
        background-color: #C8F45A !important;
        color: #29232F !important;
        transform: translateY(-2px);
    }

    /* ===== ALERTS ===== */

    .stAlert {
        border-radius: 12px;
    }

    /* ===== SIDEBAR HAMBURGER CONTROL ===== */

    [data-testid="stSidebarCollapsedControl"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
    }

    [data-testid="stSidebarCollapsedControl"] button {
        background-color: #7047D7 !important;
        border: none !important;
        border-radius: 10px !important;
    }

    [data-testid="stSidebarCollapsedControl"] button svg {
        color: #C8F45A !important;
        fill: none !important;
    }

    [data-testid="stSidebarCollapsedControl"] button:hover {
        background-color: #C8F45A !important;
    }

    [data-testid="stSidebarCollapsedControl"] button:hover svg {
        color: #29232F !important;
    }
    
    /* =================================
    CREATE ADMIN CARD
    ================================= */
    
    .st-key-create_admin_card {
        background-color: #A99ABF !important;
        padding: 35px !important;
        border-radius: 22px !important;
        border: 2px solid rgba(255,255,255,0.65) !important;
        box-shadow: 0 15px 35px rgba(0,0,0,0.20) !important;
    }
    
    /* Keep inner form transparent */
    .st-key-create_admin_card [data-testid="stForm"] {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
    }
    
    /* Labels */
    .st-key-create_admin_card .stTextInput label {
        color: #29232F !important;
        font-weight: 800 !important;
    }
    
    /* Input fields */
    .st-key-create_admin_card .stTextInput input {
        background-color: #E3D9EF !important;
        color: #29232F !important;
        border: 2px solid #D8CCE6 !important;
        border-radius: 11px !important;
    }
    
    /* ===== SUBTLE LOGIN FOOTER WATERMARK ===== */

    .footer-watermark {
        position: fixed;
        bottom: 18px;
        left: 50%;
        transform: translateX(-50%);
        text-align: center;
        display: flex;
        flex-direction: column;
        gap: 8px;
        opacity: 0.28;
        z-index: 999;
    }
    
    .footer-watermark span {
        color: #E9E6DE;
        font-size: 5px;
        letter-spacing: 1.5px;
    }
    
    .footer-watermark strong {
        color: #E9E6DE;
        font-size: 6px;
        font-weight: 600;
        letter-spacing: 1px;
        margin-top: -10px;
    }
    
    
    /* ===== DASHBOARD SIDEBAR ===== */

    [data-testid="stSidebar"] {
        background-color: #7047D7 !important;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #FFFFFF;
    }

    [data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.25);
    }

    [data-testid="stSidebar"] .stRadio label {
        color: #FFFFFF !important;
        font-weight: 600;
    }

    [data-testid="stSidebar"] .stRadio [data-testid="stMarkdownContainer"] {
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"] .stButton button {
        background-color: #C8F45A !important;
        color: #29232F !important;
        font-weight: 800 !important;
    }

    /* ===== SIDEBAR BRAND ===== */

    .sidebar-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 12px 0 18px 0;
    }

    .sidebar-brand-icon {
        background: #C8F45A;
        color: #29232F !important;
        width: 42px;
        height: 42px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 16px;
        font-weight: 900;
    }

    .sidebar-brand-title {
        color: #FFFFFF;
        font-size: 17px;
        font-weight: 900;
        letter-spacing: 1px;
    }

    .sidebar-brand-subtitle {
        color: #E2D8FF;
        font-size: 9px;
        font-weight: 700;
        letter-spacing: 1.5px;
        margin-top: 3px;
    }

    .sidebar-user {
        padding: 14px;
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.18);
        border-radius: 13px;
        margin: 10px 0 18px 0;
    }

    .sidebar-user-label {
        color: #E2D8FF;
        font-size: 9px;
        font-weight: 800;
        letter-spacing: 1.5px;
    }

    .sidebar-user-name {
        color: #FFFFFF;
        font-size: 16px;
        font-weight: 800;
        margin-top: 5px;
    }

    .sidebar-user-role {
        color: #C8F45A;
        font-size: 11px;
        margin-top: 3px;
    }

    /* ===== DASHBOARD WORKSPACE ===== */

    .st-key-dashboard_workspace {
        background-color: #F5F3F8 !important;
        padding: 32px !important;
        border-radius: 22px !important;
        min-height: 85vh;
        color: #29232F !important;
    }

    .st-key-dashboard_workspace p,
    .st-key-dashboard_workspace label {
        color: #29232F;
    }

    .dashboard-heading {
        margin-bottom: 30px;
    }

    .dashboard-eyebrow {
        color: #7047D7;
        font-size: 10px;
        font-weight: 900;
        letter-spacing: 2px;
        margin-bottom: 7px;
    }

    .dashboard-title {
        color: #29232F;
        font-size: 36px;
        font-weight: 900;
        letter-spacing: -1.5px;
    }

    .dashboard-subtitle {
        color: #81798B;
        font-size: 14px;
        margin-top: 5px;
    }

    /* ===== MAIN STATISTIC CARDS ===== */

    .dashboard-metric-card {
        min-height: 145px;
        padding: 22px;
        border-radius: 18px;
        background: #FFFFFF;
        border: 1px solid #E9E3F0;
        box-shadow: 0 5px 18px rgba(41,35,47,0.045);
    }

    .dashboard-metric-card.purple {
        border-top: 4px solid #7047D7;
    }

    .dashboard-metric-card.lime {
        border-top: 4px solid #C8F45A;
    }

    .metric-label {
        color: #81798B;
        font-size: 10px;
        font-weight: 900;
        letter-spacing: 1px;
    }

    .metric-value {
        color: #29232F;
        font-size: 34px;
        font-weight: 900;
        margin-top: 13px;
        line-height: 1;
    }

    .metric-description {
        color: #96909F;
        font-size: 11px;
        margin-top: 10px;
    }

    /* ===== SECONDARY STATISTIC CARDS ===== */

    .section-spacing {
        height: 18px;
    }

    .dashboard-secondary-card {
        background: #EAE5F2;
        border: 1px solid #DDD3EB;
        border-radius: 16px;
        padding: 20px;
        min-height: 115px;
    }

    .secondary-label {
        color: #7047D7;
        font-size: 10px;
        font-weight: 900;
        letter-spacing: 0.8px;
    }

    .secondary-value {
        color: #29232F;
        font-size: 28px;
        font-weight: 900;
        margin-top: 8px;
    }

    .secondary-description {
        color: #81798B;
        font-size: 11px;
        margin-top: 3px;
    }

    /* ===== RECENT ACTIVITY ===== */

    .activity-heading {
        margin-top: 35px;
        margin-bottom: 15px;
    }

    .activity-title {
        color: #29232F;
        font-size: 22px;
        font-weight: 900;
    }

    .activity-subtitle {
        color: #81798B;
        font-size: 12px;
        margin-top: 4px;
    }

    .st-key-dashboard_workspace [data-testid="stDataFrame"] {
        background: #FFFFFF;
        border: 1px solid #E9E3F0;
        border-radius: 14px;
        overflow: hidden;
    }
    
    /* Button */
    .st-key-create_admin_card .stFormSubmitButton button {
        background-color: #7047D7 !important;
        color: #FFFFFF !important;
    }
    /* ===== GENERAL POLISH ===== */

    h1, h2, h3 {
        letter-spacing: -1px;
    }

    /* ===== RECENT ACTIVITY EMPTY MESSAGE ===== */

    .stAlert {
        color: #FAF9F6 !important;
    }
    
    .stAlert p {
        color: #FAF9F6 !important;
        font-weight: 600 !important;
    }
    
    
    /* ==========================================
       USER MANAGEMENT WORKSPACE
    ========================================== */

    .st-key-user_management_workspace {
        background-color: #F5F3F8 !important;
        padding: 32px !important;
        border-radius: 22px !important;
        min-height: 85vh;
        color: #29232F !important;
    }

    .st-key-user_management_workspace p,
    .st-key-user_management_workspace label {
        color: #29232F !important;
    }

    /* ===== TABS ===== */

    .st-key-user_management_workspace [data-testid="stTabs"] button {
        color: #81798B !important;
        font-weight: 800 !important;
    }

    .st-key-user_management_workspace [data-testid="stTabs"] button[aria-selected="true"] {
        color: #7047D7 !important;
        border-bottom-color: #7047D7 !important;
    }

    /* ===== METRIC CARDS ===== */

    .st-key-user_management_workspace [data-testid="stMetric"] {
        background: #FFFFFF !important;
        border: 1px solid #E9E3F0 !important;
        border-top: 4px solid #7047D7 !important;
        border-radius: 16px !important;
        padding: 20px !important;
        box-shadow: 0 5px 18px rgba(41,35,47,0.045);
    }

    .st-key-user_management_workspace [data-testid="stMetricLabel"] {
        color: #81798B !important;
        font-weight: 900 !important;
    }

    .st-key-user_management_workspace [data-testid="stMetricValue"] {
        color: #29232F !important;
        font-weight: 900 !important;
    }

    /* ===== INPUT FIELDS ===== */

    .st-key-user_management_workspace .stTextInput label,
    .st-key-user_management_workspace .stSelectbox label {
        color: #403749 !important;
        font-weight: 800 !important;
    }

    .st-key-user_management_workspace .stTextInput input,
    .st-key-user_management_workspace [data-baseweb="select"] > div {
        background-color: #E3D9EF !important;
        color: #29232F !important;
        border: 1px solid #C5B5D9 !important;
        border-radius: 11px !important;
    }

    /* ===== FORMS ===== */
    
    /* ===== USER MANAGEMENT ALERT TEXT ===== */

    .st-key-user_management_workspace [data-testid="stAlert"],
    .st-key-user_management_workspace [data-testid="stAlert"] p,
    .st-key-user_management_workspace [data-testid="stAlert"] span,
    .st-key-user_management_workspace [data-testid="stAlert"] div {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    
    .st-key-user_management_workspace [data-testid="stForm"] {
        background: #EAE5F2 !important;
        border: 1px solid #DDD3EB !important;
        border-radius: 18px !important;
        padding: 24px !important;
    }

    /* ===== EMPLOYEE TABLE ===== */

    .st-key-user_management_workspace [data-testid="stDataFrame"] {
        background: #29232F !important;
        border: 1px solid #E9E3F0 !important;
        border-radius: 14px !important;
        overflow: hidden;
    }

    /* ===== SECTION HEADINGS ===== */

    .st-key-user_management_workspace h1,
    .st-key-user_management_workspace h2,
    .st-key-user_management_workspace h3 {
        color: #29232F !important;
        font-weight: 900 !important;
    }

    /* ===== DIVIDERS ===== */

    .st-key-user_management_workspace hr {
        border-color: #DDD3EB !important;
    }
    
    /* ===== SIDEBAR FOOTER ===== */

    [data-testid="stSidebar"] {
        position: relative;
    }
    
    .sidebar-footer {
        margin-top: 45px;
        padding: 20px 20px 12px 8px;
        border-top: 1px solid rgba(255,255,255,0.22);
        text-align: center;
    }
    
    .sidebar-footer span {
        display: block;
        color: #E2D8FF;
        font-size: 7px;
        font-weight: 800;
        letter-spacing: 2px;
    }
    
    .sidebar-footer strong {
        display: block;
        color: #E2D8FF;
        font-size: 12px;
        font-weight: 750;
        margin-top: 0.5px;
    }
    
    .sidebar-footer small {
        display: block;
        color: #E2D8FF;
        font-size: 8px;
        letter-spacing: 1px;
        margin-top: 4px;
    }
    
    /* ===== HIDE DEFAULT SIDEBAR PAGE NAVIGATION ===== */

    [data-testid="stSidebarNav"] {
        display: none !important;
    }
    
    
    /* ==========================================
       DEPARTMENT MANAGEMENT WORKSPACE
    ========================================== */

    .st-key-department_management_workspace {
        background-color: #F5F3F8 !important;
        padding: 32px !important;
        border-radius: 22px !important;
        min-height: 85vh;
        color: #29232F !important;
    }

    .st-key-department_management_workspace p,
    .st-key-department_management_workspace label {
        color: #29232F !important;
    }

    /* ===== TABS ===== */

    .st-key-department_management_workspace [data-testid="stTabs"] button {
        color: #81798B !important;
        font-weight: 800 !important;
    }

    .st-key-department_management_workspace [data-testid="stTabs"] button[aria-selected="true"] {
        color: #7047D7 !important;
        border-bottom-color: #7047D7 !important;
    }

    /* ===== METRIC CARDS ===== */

    .st-key-department_management_workspace [data-testid="stMetric"] {
        background: #FFFFFF !important;
        border: 1px solid #E9E3F0 !important;
        border-top: 4px solid #7047D7 !important;
        border-radius: 16px !important;
        padding: 20px !important;
        box-shadow: 0 5px 18px rgba(41,35,47,0.045);
    }

    .st-key-department_management_workspace [data-testid="stMetricLabel"] {
        color: #81798B !important;
        font-weight: 900 !important;
    }

    .st-key-department_management_workspace [data-testid="stMetricValue"] {
        color: #29232F !important;
        font-weight: 900 !important;
    }
    
    /* ===== INPUT LABELS ===== */

    .st-key-department_management_workspace .stTextInput label,
    .st-key-department_management_workspace .stTextArea label,
    .st-key-department_management_workspace .stSelectbox label {
        color: #403749 !important;
        font-weight: 800 !important;
    }

    /* ===== TEXT INPUTS ===== */

    .st-key-department_management_workspace .stTextInput input,
    .st-key-department_management_workspace .stTextArea textarea {
        background-color: #E3D9EF !important;
        color: #29232F !important;
        border: 1px solid #C5B5D9 !important;
        border-radius: 11px !important;
    }
    
    /* ===== CONSISTENT DEPARTMENT PLACEHOLDERS ===== */

    .st-key-department_management_workspace input::placeholder,
    .st-key-department_management_workspace textarea::placeholder {
        color: #81798B !important;
        opacity: 1 !important;
    }

    /* ===== SELECT BOX ===== */

    .st-key-department_management_workspace [data-baseweb="select"] > div {
        background-color: #E3D9EF !important;
        color: #29232F !important;
        border: 1px solid #C5B5D9 !important;
        border-radius: 11px !important;
    }

    /* ===== FORM CARD ===== */

    .st-key-department_management_workspace [data-testid="stForm"] {
        background: #EAE5F2 !important;
        border: 1px solid #DDD3EB !important;
        border-radius: 18px !important;
        padding: 24px !important;
    }

    /* ===== SECTION HEADINGS ===== */

    .st-key-department_management_workspace h1,
    .st-key-department_management_workspace h2,
    .st-key-department_management_workspace h3 {
        color: #29232F !important;
        font-weight: 900 !important;
    }

    /* ===== TABLE ===== */

    .st-key-department_management_workspace [data-testid="stDataFrame"] {
        background: #FFFFFF !important;
        border: 1px solid #E9E3F0 !important;
        border-radius: 14px !important;
        overflow: hidden;
    }

    /* ===== DIVIDERS ===== */

    .st-key-department_management_workspace hr {
        border-color: #DDD3EB !important;
    }

    /* ===== ALERTS ===== */

    .st-key-department_management_workspace [data-testid="stAlert"] {
        border-radius: 12px !important;
    }
    
    /* ===== DEPARTMENT ALERT TEXT ===== */

    .st-key-department_management_workspace [data-testid="stAlert"],
    .st-key-department_management_workspace [data-testid="stAlert"] p,
    .st-key-department_management_workspace [data-testid="stAlert"] span,
    .st-key-department_management_workspace [data-testid="stAlert"] div {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }
     
    /* ===== USER MANAGEMENT METRIC ACCENTS ===== */

    .st-key-user_management_workspace .st-key-user_metric_purple [data-testid="stMetric"],
    .st-key-user_management_workspace .st-key-user_metric_purple_2 [data-testid="stMetric"] {
        border-top-color: #7047D7 !important;
    }
    
    .st-key-user_management_workspace .st-key-user_metric_lime [data-testid="stMetric"] {
        border-top-color: #C8F45A !important;
    }
    
    /* ===== DEPARTMENT METRIC ACCENT STRIPS ===== */

    .st-key-department_management_workspace
    .st-key-department_metric_purple [data-testid="stMetric"],
    .st-key-department_management_workspace
    .st-key-department_metric_purple_2 [data-testid="stMetric"] {
        border-top-color: #7047D7 !important;
    }
    
    .st-key-department_management_workspace
    .st-key-department_metric_lime [data-testid="stMetric"] {
        border-top-color: #C8F45A !important;
    }

    /* ===== CREATE ADMIN DIVIDER ONLY ===== */

    .st-key-create_admin_divider hr {
        border: none !important;
        height: 2px !important;
        background-color: #E9E6DE !important;
        opacity: 1 !important;
    }
    
    
    /* ==========================================
       DATABASE MANAGEMENT WORKSPACE
    ========================================== */

    .st-key-database_management_workspace {
        background-color: #F5F3F8 !important;
        padding: 32px !important;
        border-radius: 22px !important;
        min-height: 85vh;
        color: #29232F !important;
    }

    .st-key-database_management_workspace p,
    .st-key-database_management_workspace label {
        color: #29232F !important;
    }

    /* ===== TABS ===== */

    .st-key-database_management_workspace
    [data-testid="stTabs"] button {
        color: #81798B !important;
        font-weight: 800 !important;
    }

    .st-key-database_management_workspace
    [data-testid="stTabs"] button[aria-selected="true"] {
        color: #7047D7 !important;
        border-bottom-color: #7047D7 !important;
    }

    /* ===== METRIC CARDS ===== */

    .st-key-database_management_workspace
    [data-testid="stMetric"] {
        background: #FFFFFF !important;
        border: 1px solid #E9E3F0 !important;
        border-top: 4px solid #7047D7 !important;
        border-radius: 16px !important;
        padding: 20px !important;
        box-shadow: 0 5px 18px rgba(41,35,47,0.045);
    }

    .st-key-database_management_workspace
    [data-testid="stMetricLabel"] {
        color: #81798B !important;
        font-weight: 900 !important;
    }

    .st-key-database_management_workspace
    [data-testid="stMetricValue"] {
        color: #29232F !important;
        font-weight: 900 !important;
    }

    .st-key-database_management_workspace
    .st-key-database_metric_lime [data-testid="stMetric"] {
        border-top-color: #C8F45A !important;
    }

    /* ===== INPUT LABELS ===== */

    .st-key-database_management_workspace .stTextInput label,
    .st-key-database_management_workspace .stTextArea label,
    .st-key-database_management_workspace .stSelectbox label {
        color: #403749 !important;
        font-weight: 800 !important;
    }

    /* ===== INPUT FIELDS ===== */

    .st-key-database_management_workspace .stTextInput input,
    .st-key-database_management_workspace .stTextArea textarea {
        background-color: #E3D9EF !important;
        color: #29232F !important;
        border: 1px solid #C5B5D9 !important;
        border-radius: 11px !important;
    }

    .st-key-database_management_workspace
    [data-baseweb="select"] > div {
        background-color: #E3D9EF !important;
        color: #29232F !important;
        border: 1px solid #C5B5D9 !important;
        border-radius: 11px !important;
    }

    .st-key-database_management_workspace input::placeholder,
    .st-key-database_management_workspace textarea::placeholder {
        color: #81798B !important;
        opacity: 1 !important;
    }

    /* ===== FORM CARD ===== */

    .st-key-database_management_workspace [data-testid="stForm"] {
        background: #EAE5F2 !important;
        border: 1px solid #DDD3EB !important;
        border-radius: 18px !important;
        padding: 24px !important;
    }

    /* ===== HEADINGS ===== */

    .st-key-database_management_workspace h1,
    .st-key-database_management_workspace h2,
    .st-key-database_management_workspace h3 {
        color: #29232F !important;
        font-weight: 900 !important;
    }

    /* ===== TABLE ===== */

    .st-key-database_management_workspace [data-testid="stDataFrame"] {
        background: #FFFFFF !important;
        border: 1px solid #E9E3F0 !important;
        border-radius: 14px !important;
        overflow: hidden;
    }

    /* ===== DIVIDERS ===== */

    .st-key-database_management_workspace hr {
        border-color: #DDD3EB !important;
    }

    /* ===== ALERTS ===== */

    .st-key-database_management_workspace [data-testid="stAlert"],
    .st-key-database_management_workspace [data-testid="stAlert"] p,
    .st-key-database_management_workspace [data-testid="stAlert"] span,
    .st-key-database_management_workspace [data-testid="stAlert"] div {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }

    
    </style>
    """
