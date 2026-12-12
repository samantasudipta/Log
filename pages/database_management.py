
import streamlit as st

from db import (
    get_all_databases,
    get_database_owners,
    create_managed_database,
    update_managed_database
)


def database_management_page():

    try:
        databases = get_all_databases()
        owners = get_database_owners()

    except Exception:
        st.error(
            "Unable to load database information. "
            "Please check your database connection."
        )
        return

    with st.container(key="database_management_workspace"):

        # ===== PAGE HEADING =====

        st.markdown(
            """
            <div class="dashboard-heading">
                <div class="dashboard-eyebrow">
                    GOVERNANCE
                </div>
                <div class="dashboard-title">
                    Database Management
                </div>
                <div class="dashboard-subtitle">
                    Register and manage organizational databases.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ===== STATISTICS =====

        total_databases = len(databases)

        col1, col2 = st.columns(2)

        with col1:
            with st.container(key="database_metric_purple"):
                st.metric(
                    "TOTAL DATABASES",
                    total_databases
                )

        with col2:
            with st.container(key="database_metric_lime"):
                st.metric(
                    "ASSIGNED OWNERS",
                    sum(
                        1 for database in databases
                        if database["owner_user_id"] is not None
                    )
                )

        st.divider()

        # ===== TABS =====

        tab1, tab2, tab3 = st.tabs([
            "Register Database",
            "Database Records",
            "Edit Database"
        ])

        # ===== REGISTER DATABASE =====

        with tab1:

            st.subheader("Register New Database")

            st.write(
                "Add a database to the governance system."
            )

            owner_options = [None] + [
                owner["id"] for owner in owners
            ]

            owner_lookup = {
                owner["id"]: owner for owner in owners
            }

            with st.form("register_database_form"):

                database_name = st.text_input(
                    "Database Name",
                    placeholder="Enter database name"
                )

                description = st.text_area(
                    "Description",
                    placeholder="Describe the database purpose"
                )

                selected_owner = st.selectbox(
                    "Database Owner",
                    options=owner_options,
                    format_func=lambda owner_id: (
                        "Unassigned"
                        if owner_id is None
                        else owner_lookup[owner_id]["name"]
                        + " — "
                        + owner_lookup[owner_id]["email"]
                    )
                )

                submitted = st.form_submit_button(
                    "REGISTER DATABASE",
                    use_container_width=True
                )

                if submitted:

                    if not database_name.strip():
                        st.error(
                            "Please enter a database name."
                        )

                    else:
                        try:
                            success, message = create_managed_database(
                                database_name,
                                description,
                                selected_owner
                            )

                            if success:
                                st.success(message)
                                st.rerun()

                            else:
                                st.error(message)

                        except ValueError as error:
                            st.error(str(error))

                        except Exception:
                            st.error(
                                "Unable to register database. "
                                "Please check the database connection."
                            )

        # ===== DATABASE RECORDS =====

        with tab2:

            st.subheader("Registered Databases")

            search = st.text_input(
                "Search Databases",
                placeholder="Search by database name..."
            )

            filtered_databases = [
                database for database in databases
                if search.strip().lower()
                in database["database_name"].lower()
            ]

            st.caption(
                f"Showing {len(filtered_databases)} database(s)"
            )

            if filtered_databases:

                database_rows = []

                for database in filtered_databases:

                    created_at = database["created_at"]

                    if created_at:
                        created_at = created_at.strftime(
                            "%d %b %Y"
                        )

                    database_rows.append({
                        "ID": database["id"],
                        "Database Name": database["database_name"],
                        "Description": database["description"] or "—",
                        "Owner": database["owner_name"] or "Unassigned",
                        "Created On": created_at or "—"
                    })

                st.dataframe(
                    database_rows,
                    use_container_width=True,
                    hide_index=True
                )

            else:
                st.info("No database records found.")

        # ===== EDIT DATABASE =====

        with tab3:

            st.subheader("Update Database Information")

            if not databases:

                st.info(
                    "No databases are available to edit."
                )

            else:

                database_lookup = {
                    database["id"]: database
                    for database in databases
                }

                database_ids = [
                    database["id"]
                    for database in databases
                ]

                selected_database_id = st.selectbox(
                    "Select Database",
                    options=database_ids,
                    format_func=lambda database_id:
                        database_lookup[database_id]["database_name"]
                )

                selected_database = database_lookup[
                    selected_database_id
                ]

                owner_options = [None] + [
                    owner["id"] for owner in owners
                ]

                owner_lookup = {
                    owner["id"]: owner for owner in owners
                }

                current_owner = selected_database["owner_user_id"]

                if current_owner not in owner_options:
                    current_owner = None

                with st.form("edit_database_form"):

                    updated_name = st.text_input(
                        "Database Name",
                        value=selected_database["database_name"]
                    )

                    updated_description = st.text_area(
                        "Description",
                        value=selected_database["description"] or ""
                    )

                    updated_owner = st.selectbox(
                        "Database Owner",
                        options=owner_options,
                        index=owner_options.index(current_owner),
                        format_func=lambda owner_id: (
                            "Unassigned"
                            if owner_id is None
                            else owner_lookup[owner_id]["name"]
                            + " — "
                            + owner_lookup[owner_id]["email"]
                        )
                    )

                    submitted = st.form_submit_button(
                        "SAVE CHANGES",
                        use_container_width=True
                    )

                    if submitted:

                        if not updated_name.strip():
                            st.error(
                                "Database name cannot be empty."
                            )

                        else:
                            try:
                                success, message = update_managed_database(
                                    selected_database_id,
                                    updated_name,
                                    updated_description,
                                    updated_owner
                                )

                                if success:
                                    st.success(message)
                                    st.rerun()

                                else:
                                    st.error(message)

                            except ValueError as error:
                                st.error(str(error))

                            except Exception:
                                st.error(
                                    "Unable to update database information."
                                )
