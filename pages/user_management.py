
import streamlit as st
from db import (
    get_all_users,
    get_all_departments,
    create_user,
    update_user,
    update_user_status
)


def user_management_page():

    with st.container(key="user_management_workspace"):
        st.markdown(
            """
            <div class="dashboard-heading">
                <div class="dashboard-eyebrow">GOVERNANCE</div>
                <div class="dashboard-title">User Management</div>
                <div class="dashboard-subtitle">
                    Manage employees and their organizational access profiles.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        try:
            users = get_all_users()
            departments = get_all_departments()

        except Exception:
            st.error("Unable to load user information.")
            return

        total_users = len(users)
        active_users = sum(
            1 for user in users if user["status"] == "ACTIVE"
        )
        inactive_users = total_users - active_users

        # Statistics
        col1, col2, col3 = st.columns(3)

        with col1:
            with st.container(key="user_metric_purple"):
                st.metric("TOTAL USERS", total_users)

        with col2:
            with st.container(key="user_metric_lime"):
                st.metric("ACTIVE USERS", active_users)

        with col3:
            with st.container(key="user_metric_purple_2"):
                st.metric("INACTIVE USERS", inactive_users)

        st.divider()

        # Add and Edit tabs
        add_tab, edit_tab, view_tab = st.tabs(
            ["Add Employee", "Edit Employee", "View Employees"]
        )

        # ADD EMPLOYEE
        with add_tab:

            st.subheader("Register New Employee")

            department_options = {
                department["department_name"]: department["id"]
                for department in departments
            }

            with st.form("add_employee_form"):

                name = st.text_input(
                    "Full Name",
                    placeholder="Enter employee name"
                )

                email = st.text_input(
                    "Email Address",
                    placeholder="Enter employee email"
                )

                department_name = st.selectbox(
                    "Department",
                    ["None"] + list(department_options.keys())
                )

                submitted = st.form_submit_button(
                    "ADD EMPLOYEE",
                    use_container_width=True
                )

                if submitted:

                    if not name.strip() or not email.strip():
                        st.error("Please fill in all required fields.")

                    elif "@" not in email or "." not in email:
                        st.error("Please enter a valid email address.")

                    else:
                        department_id = (
                            department_options.get(department_name)
                        )

                        try:
                            user_id = create_user(
                                name.strip(),
                                email.strip(),
                                department_id
                            )

                            st.toast(
                                "Employee registered successfully!",
                                icon="✅",
                                duration="short"
                            )

                        except Exception:
                            st.toast(
                            "Unableto register employee."
                            "The email may already exist.",
                            icon = "❌",
                            duration = "short"
                            )

        # EDIT EMPLOYEE
        with edit_tab:

            st.subheader("Edit Employee Information")

            if users:

                user_options = {
                    f'{user["name"]} (ID: {user["id"]})': user
                    for user in users
                }

                selected_user_label = st.selectbox(
                    "Select Employee",
                    list(user_options.keys()),
                    key="edit_user_select"
                )

                selected_user = user_options[selected_user_label]

                with st.form("edit_employee_form"):

                    updated_name = st.text_input(
                        "Full Name",
                        value=selected_user["name"]
                    )

                    updated_email = st.text_input(
                        "Email Address",
                        value=selected_user["email"]
                    )

                    department_names = (
                        ["None"] + list(department_options.keys())
                    )

                    current_department = selected_user["department_name"]

                    selected_department = st.selectbox(
                        "Department",
                        department_names,
                        index=(
                            department_names.index(current_department)
                            if current_department in department_names
                            else 0
                        )
                    )

                    update_submitted = st.form_submit_button(
                        "SAVE CHANGES",
                        use_container_width=True
                    )

                    if update_submitted:

                        if not updated_name.strip() or not updated_email.strip():
                            st.error("Name and email are required.")

                        elif "@" not in updated_email or "." not in updated_email:
                            st.error("Please enter a valid email address.")

                        else:
                            department_id = department_options.get(
                                selected_department
                            )

                            try:
                                update_user(
                                    selected_user["id"],
                                    updated_name.strip(),
                                    updated_email.strip(),
                                    department_id
                                )

                                st.toast(
                                    "Employee updated successfully!",
                                    icon="✅",
                                    duration="short"
                                )

                            except Exception:
                                st.toast(
                                    "Unable to update employee.",
                                    icon="❌",
                                    duration="short"
                                )

            else:
                st.info("No employees are registered yet.")

        # VIEW EMPLOYEES
        with view_tab:

            st.subheader("Registered Employees")

            if users:

                search = st.text_input(
                    "Search employees",
                    placeholder="Search by name or email..."
                )

                filtered_users = [
                    user for user in users
                    if search.lower() in user["name"].lower()
                    or search.lower() in user["email"].lower()
                ]

                display_data = []

                for user in filtered_users:

                    display_data.append({
                        "ID": user["id"],
                        "Name": user["name"],
                        "Email": user["email"],
                        "Department": user["department_name"] or "Unassigned",
                        "Status": user["status"],
                        "Created": user["created_at"]
                    })

                st.dataframe(
                    display_data,
                    use_container_width=True,
                    hide_index=True
                )

                st.divider()

                st.subheader("Employee Status Management")

                selected_user_label = st.selectbox(
                    "Select Employee",
                    [
                        f'{user["name"]} (ID: {user["id"]})'
                        for user in users
                    ],
                    key="status_user_select"
                )

                selected_status_user = next(
                    user for user in users
                    if f'{user["name"]} (ID: {user["id"]})'
                    == selected_user_label
                )

                current_status = selected_status_user["status"]

                new_status = (
                    "INACTIVE" if current_status == "ACTIVE"
                    else "ACTIVE"
                )

                if st.button(
                    f"{'DEACTIVATE' if new_status == 'INACTIVE' else 'ACTIVATE'} EMPLOYEE",
                    use_container_width=True
                ):

                    try:
                        update_user_status(
                            selected_status_user["id"],
                            new_status
                        )

                        st.toast(
                            "Employee status updated successfully!",
                            icon="✅",
                            duration="short"
                        )

                    except Exception:
                        st.toast(
                            "Unable to update employee status.",
                            icon="❌",
                            duration="short"
                        )

            else:
                st.info("No employees registered yet.")
