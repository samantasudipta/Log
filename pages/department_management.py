
import streamlit as st

from db import (
    get_all_departments,
    create_department,
    update_department,
    update_department_status
)


def department_management_page():

    with st.container(key="department_management_workspace"):

        st.markdown(
            """
            <div class="dashboard-heading">
                <div class="dashboard-eyebrow">GOVERNANCE</div>
                <div class="dashboard-title">Department Management</div>
                <div class="dashboard-subtitle">
                    Manage organizational departments and their availability.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Load departments
        try:
            departments = get_all_departments()

        except Exception:
            st.error("Unable to load department information.")
            return

        # Statistics
        total_departments = len(departments)

        active_departments = sum(
            1 for department in departments
                if department["status"] == "ACTIVE"
        )

        inactive_departments = (
            total_departments - active_departments
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            with st.container(key="department_metric_purple"):
                st.metric("TOTAL DEPARTMENTS", total_departments)

        with col2:
            with st.container(key="department_metric_lime"):
                st.metric("ACTIVE DEPARTMENTS", active_departments)

        with col3:
            with st.container(key="department_metric_purple_2"):
                st.metric("INACTIVE DEPARTMENTS", inactive_departments)
        st.divider()

        # Tabs
        add_tab, edit_tab, view_tab = st.tabs(
            ["Add Department", "Edit Department", "View Departments"]
        )

        # =====================================
        # ADD DEPARTMENT
        # =====================================

        with add_tab:

            st.subheader("Register New Department")

            with st.form("add_department_form"):

                department_name = st.text_input(
                    "Department Name",
                    placeholder="Enter department name"
                )

                description = st.text_area(
                    "Department Description",
                    placeholder="Describe the department's responsibilities..."
                )

                submitted = st.form_submit_button(
                    "ADD DEPARTMENT",
                    use_container_width=True
                )

                if submitted:

                    if not department_name.strip():
                        st.error("Department name is required.")

                    elif len(department_name.strip()) > 100:
                        st.error(
                            "Department name cannot exceed 100 characters."
                        )

                    else:
                        try:
                            department_id = create_department(
                                department_name,
                                description
                            )

                            st.toast(
                                f"Department created successfully! ID: {department_id}",
                                icon="✅",
                                duration="short"
                            )

                        except ValueError as error:
                            st.error(str(error))

                        except Exception:
                            st.toast(
                                "Unable to create department. "
                                "Please check your database connection.",
                                icon = "❌",
                                duration = "short"
                            )

        # =====================================
        # EDIT DEPARTMENT
        # =====================================

        with edit_tab:

            st.subheader("Edit Department Information")

            if departments:

                department_options = {
                    f'{department["department_name"]} '
                    f'(ID: {department["id"]})': department
                    for department in departments
                }

                selected_label = st.selectbox(
                    "Select Department",
                    list(department_options.keys()),
                    key="edit_department_select"
                )

                selected_department = department_options[selected_label]

                with st.form("edit_department_form"):

                    updated_name = st.text_input(
                        "Department Name",
                        value=selected_department["department_name"]
                    )

                    updated_description = st.text_area(
                        "Department Description",
                        value=selected_department["description"] or ""
                    )

                    update_submitted = st.form_submit_button(
                        "SAVE CHANGES",
                        use_container_width=True
                    )

                    if update_submitted:

                        if not updated_name.strip():
                            st.error("Department name is required.")

                        elif len(updated_name.strip()) > 100:
                            st.error(
                                "Department name cannot exceed 100 characters."
                            )

                        else:
                            try:
                                update_department(
                                    selected_department["id"],
                                    updated_name,
                                    updated_description
                                )

                                st.toast(
                                    "Department updated successfully!",
                                    icon = "✅",
                                    duration = "short"
                                )

                            except ValueError as error:
                                st.error(str(error))

                            except Exception:
                                st.toast(
                                    "Unable to update department.",
                                icon = "❌",
                                duration = "short"
                                )

            else:
                st.info("No departments are registered yet.")

        # =====================================
        # VIEW DEPARTMENTS
        # =====================================

        with view_tab:

            st.subheader("Registered Departments")

            if departments:

                search = st.text_input(
                    "Search Departments",
                    placeholder="Search by department name..."
                )

                filtered_departments = [
                    department for department in departments
                    if search.lower() in
                    department["department_name"].lower()
                ]

                display_data = []

                for department in filtered_departments:

                    display_data.append({
                        "ID": department["id"],
                        "Department": department["department_name"],
                        "Description": department["description"] or "—",
                        "Status": department["status"],
                        "Created": department["created_at"]
                    })

                st.dataframe(
                    display_data,
                    use_container_width=True,
                    hide_index=True
                )

                st.divider()

                # Department Status Management

                st.subheader("Department Status Management")

                selected_label = st.selectbox(
                    "Select Department",
                    [
                        f'{department["department_name"]} '
                        f'(ID: {department["id"]})'
                        for department in departments
                    ],
                    key="status_department_select"
                )

                selected_department = next(
                    department for department in departments
                    if (
                        f'{department["department_name"]} '
                        f'(ID: {department["id"]})'
                    ) == selected_label
                )

                current_status = selected_department["status"]

                new_status = (
                    "INACTIVE" if current_status == "ACTIVE"
                    else "ACTIVE"
                )

                button_label = (
                    "DEACTIVATE DEPARTMENT"
                    if new_status == "INACTIVE"
                    else "ACTIVATE DEPARTMENT"
                )

                if st.button(
                    button_label,
                    use_container_width=True
                ):

                    try:
                        update_department_status(
                            selected_department["id"],
                            new_status
                        )

                        st.toast(
                            "Department status updated successfully!",
                            icon="✅", duration="short"
                        )

                        st.rerun()

                    except Exception:
                        st.toast("Unable to update department status.", icon="❌", duration="short")

            else:
                st.info("No departments registered yet.")
