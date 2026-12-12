
import streamlit as st
from pages.user_management import user_management_page
from pages.department_management import department_management_page
from pages.database_management import database_management_page
from db import get_dashboard_data
from auth import authenticate_admin,create_admin
from styles import load_css


# Page configuration
st.set_page_config(
    page_title="DB Access",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# Load custom CSS
st.markdown(load_css(), unsafe_allow_html=True)


# Initialize session state
if "admin" not in st.session_state:
    st.session_state.admin = None


def login_page():

    left, right = st.columns([1.2, 1])

    with left:
        st.markdown(
            """
            <div style="padding-top:100px;">
             <div class="main-heading">
                 DB <span>ACCESS.</span>
             </div>
                <br>
                <div class="sub-heading">
                    Secure access.<br>
                    Complete visibility.<br>
                    Total control.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div style="
                margin-top:70px;
                color:#E9E6DE;
                font-size:13px;
                opacity:0.65;
            ">
                DATABASE SECURITY MANAGEMENT SYSTEM
            </div>
            """,
            unsafe_allow_html=True
        )


    with right:

        with st.container(key="login_card"):

            st.markdown(
                """
                <div class="login-title">
                    Welcome back.
                </div>

                <div class="login-description">
                    Sign in to your governance workspace.
                </div>

                <br>
                """,
                unsafe_allow_html=True
            )

            with st.form("login_form"):

                username = st.text_input(
                    "Username",
                    placeholder="Enter your username"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                submitted = st.form_submit_button(
                    "SIGN IN →",
                    use_container_width=True
                )

                if submitted:

                    if not username.strip() or not password:
                        st.error(
                            "Please enter both username and password."
                        )

                    else:
                        try:
                            admin = authenticate_admin(
                                username.strip(),
                                password
                            )

                            if admin:
                                st.session_state.admin = admin
                                st.rerun()

                            else:
                                st.error(
                                    "Invalid username or password."
                                )

                        except Exception:
                            st.error(
                                "Unable to complete login. "
                                "Please check the database connection."
                            )

            if submitted:

                if not username.strip() or not password:
                    st.error("Please enter both username and password.")

                else:
                    try:
                        admin = authenticate_admin(
                            username.strip(),
                            password
                        )

                        if admin:
                            st.session_state.admin = admin
                            st.rerun()

                        else:
                            st.error("Invalid username or password.")

                    except Exception:
                        st.error(
                            "Unable to complete login. "
                            "Please check the database connection."
                        )

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="footer-watermark">
            <span>Powered by</span>
            <strong>SS Tech Pvt. Ltd.</strong>
        </div>
        """,
        unsafe_allow_html=True
    )


def create_admin_page():

    st.title("Create Administrator")

    st.write(
        "Register a new administrator for DB Access."
    )

    with st.container(key="create_admin_divider"):
        st.divider()

    # Outer styled card
    with st.container(key="create_admin_card"):

        with st.form("create_admin_form"):

            username = st.text_input(
                "Username",
                placeholder="Enter username"
            )

            email = st.text_input(
                "Email Address",
                placeholder="Enter email address"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Create a password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Re-enter password"
            )

            submitted = st.form_submit_button(
                "CREATE ADMIN ACCOUNT",
                use_container_width=True
            )

            if submitted:

                username = username.strip()
                email = email.strip()

                if not username or not email or not password:
                    st.error("Please fill in all fields.")

                elif "@" not in email or "." not in email:
                    st.error("Please enter a valid email address.")

                elif len(password.encode("utf-8")) > 72:
                    st.error("Password must be 72 bytes or fewer.")

                elif not confirm_password:
                    st.error("Please confirm the password.")

                elif password != confirm_password:
                    st.error("Passwords do not match.")

                else:
                    try:
                        admin_id = create_admin(
                            username,
                            email,
                            password
                        )

                        st.success(
                            f"Administrator '{username}' created successfully!"
                        )

                        st.info(f"Admin ID: {admin_id}")

                    except Exception:
                        st.error(
                            "Unable to create administrator. "
                            "The username or email may already exist, "
                            "or a database error occurred."
                        )

def dashboard_page():

    admin = st.session_state.admin

    # ===== SIDEBAR =====

    st.sidebar.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-brand-icon">DB</div>
            <div>
                <div class="sidebar-brand-title">DB ACCESS</div>
                <div class="sidebar-brand-subtitle">GOVERNANCE PANEL</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.divider()

    page = st.sidebar.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "User Management",
            "Department Management",
            "Database Management",
            "Create Admin"
        ]
    )

    st.sidebar.divider()

    st.sidebar.markdown(
        f"""
        <div class="sidebar-user">
            <div class="sidebar-user-label">SIGNED IN AS</div>
            <div class="sidebar-user-name">{admin['username']}</div>
            <div class="sidebar-user-role">Administrator</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.sidebar.button("LOG OUT", use_container_width=True):
        st.session_state.admin = None
        st.rerun()

    # ===== SIDEBAR FOOTER =====

    st.sidebar.markdown(
        """
        <div class="sidebar-footer">
            <span>POWERED BY</span>
            <strong>SS Tech Pvt.Ltd.</strong>
            <small>DB ACCESS · GOVERNANCE SYSTEM</small>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ===== PAGE CONTENT =====

    if page == "Dashboard":

        try:
            dashboard_data = get_dashboard_data()
            stats = dashboard_data["stats"]
            recent_activity = dashboard_data["recent_activity"]

        except Exception:
            st.error(
                "Unable to load dashboard information. "
                "Please check your database connection."
            )
            return

        with st.container(key="dashboard_workspace"):

            # Page heading
            st.markdown(
                """
                <div class="dashboard-heading">
                    <div class="dashboard-eyebrow">OVERVIEW</div>
                    <div class="dashboard-title">Dashboard</div>
                    <div class="dashboard-subtitle">
                        Monitor users, database access and security activity.
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            # First row of statistics
            st.markdown('<div class="stats-grid">', unsafe_allow_html=True)

            metric_columns = st.columns(4)

            metrics = [
                ("TOTAL USERS", stats["total_users"], "Registered users", "purple"),
                ("MANAGED DATABASES", stats["total_databases"], "Databases tracked", "lime"),
                ("PENDING REQUESTS", stats["pending_requests"], "Awaiting review", "purple"),
                ("ACTIVE GRANTS", stats["active_grants"], "Currently valid access", "lime"),
            ]

            for column, metric in zip(metric_columns, metrics):
                label, value, description, accent = metric

                with column:
                    st.markdown(
                        f"""
                        <div class="dashboard-metric-card {accent}">
                            <div class="metric-label">{label}</div>
                            <div class="metric-value">{value or 0}</div>
                            <div class="metric-description">{description}</div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            st.markdown("</div>", unsafe_allow_html=True)

            # Second row of statistics
            st.markdown("<div class='section-spacing'></div>", unsafe_allow_html=True)

            secondary_columns = st.columns(3)

            secondary_metrics = [
                ("OPEN SECURITY RISKS", stats["open_risks"], "Needs attention"),
                ("EXPIRING IN 7 DAYS", stats["expiring_soon"], "Access nearing expiry"),
                ("PAST-DUE GRANTS", stats["expired_grants"], "Expiry date has passed"),
            ]

            for column, metric in zip(secondary_columns, secondary_metrics):
                label, value, description = metric

                with column:
                    st.markdown(
                        f"""
                        <div class="dashboard-secondary-card">
                            <div class="secondary-label">{label}</div>
                            <div class="secondary-value">{value or 0}</div>
                            <div class="secondary-description">{description}</div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            # Recent activity
            st.markdown(
                """
                <div class="activity-heading">
                    <div>
                        <div class="activity-title">Recent Activity</div>
                        <div class="activity-subtitle">
                            Latest administrative actions recorded in the system.
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            if recent_activity:

                activity_rows = []

                for activity in recent_activity:
                    created_at = activity["created_at"]

                    if created_at:
                        created_at = created_at.strftime("%d %b %Y, %I:%M %p")

                    activity_rows.append({
                        "Date & Time": created_at or "—",
                        "Administrator": activity["username"] or "System",
                        "Action": activity["action"] or "—",
                        "Entity": activity["entity_type"] or "—",
                        "Details": activity["description"] or "—"
                    })

                st.dataframe(
                    activity_rows,
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.info("No administrative activity has been recorded yet.")


    elif page == "User Management":

        user_management_page()

    elif page == "Department Management":

        department_management_page()

    elif page == "Database Management":

        database_management_page()

    elif page == "Create Admin":

        create_admin_page()

# ===== APP NAVIGATION =====

if st.session_state.admin is None:
    login_page()
else:
    dashboard_page()


