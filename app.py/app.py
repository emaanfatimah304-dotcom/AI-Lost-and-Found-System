
import streamlit as st
import os
import uuid

from datetime import date

from matching import match_items

from database import (
    create_tables,
    insert_lost_item,
    insert_found_item,
    get_lost_items,
    get_found_items
)


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Lost & Found System",
    page_icon="🔍",
    layout="wide"
)

create_tables()


# ---------------- DARK BLUE DESIGN ----------------

st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: #F8FAFC;
}

h1, h2, h3 {
    color: #60A5FA !important;
}

p, label, .stMarkdown {
    color: #E2E8F0;
}

.main-title {
    text-align: center;
    color: #60A5FA;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #CBD5E1;
    font-size: 17px;
}

div.stButton > button {
    background-color: #2563EB;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 15px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
    border: 1px solid #60A5FA;
}

div[data-testid="stForm"] {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #1E293B;
    border-radius: 12px;
}

hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)


# ---------------- IMAGE UPLOAD ----------------

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def save_image(uploaded_file):

    if uploaded_file is None:
        return ""

    extension = os.path.splitext(uploaded_file.name)[1]

    filename = str(uuid.uuid4()) + extension

    image_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    with open(image_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    return image_path


# ---------------- SESSION STATE ----------------

if "page" not in st.session_state:
    st.session_state.page = "Home"


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🔍 AI-Based Lost & Found System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Find Your Lost Belongings Easily!</div>',
    unsafe_allow_html=True
)

st.markdown("---")


# ---------------- NAVIGATION ----------------

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("🏠 Home", use_container_width=True):
        st.session_state.page = "Home"

with col2:
    if st.button("📦 Report Lost", use_container_width=True):
        st.session_state.page = "Report Lost Item"

with col3:
    if st.button("🎒 Report Found", use_container_width=True):
        st.session_state.page = "Report Found Item"

with col4:
    if st.button("📋 Records", use_container_width=True):
        st.session_state.page = "View Records"

with col5:
    if st.button("🤖 AI Matching", use_container_width=True):
        st.session_state.page = "AI Matching"


st.markdown("---")


# ---------------- HOME PAGE ----------------

if st.session_state.page == "Home":

    st.subheader("Welcome to Lost & Found System")

    st.write(
        "This system helps people report lost and found items. "
        "It also uses AI-based text similarity to identify possible matches."
    )

    st.markdown("---")

    st.subheader("About Our System")

    st.write(
        "The AI-Based Lost and Found Matching System provides "
        "a simple platform where users can report missing belongings "
        "and register items they have found."
    )

    st.markdown("---")

    st.subheader("Main Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📦 Report Lost Items")
        st.info("🎒 Report Found Items")
        st.info("🖼️ Upload Item Images")

    with col2:
        st.info("📋 View Saved Records")
        st.info("🤖 AI-Based Item Matching")
        st.info("💾 SQLite Database Storage")


# ---------------- REPORT LOST ITEM ----------------

elif st.session_state.page == "Report Lost Item":

    st.subheader("📦 Report Lost Item")

    st.write("Enter the details of your lost item.")

    with st.form("lost_form"):

        item_name = st.text_input("Item Name")

        category = st.selectbox(
            "Category",
            [
                "Electronics",
                "Accessories",
                "Books",
                "Clothing",
                "Documents",
                "Other"
            ]
        )

        description = st.text_area("Description")

        location = st.text_input("Lost Location")

        item_date = st.date_input(
            "Date Lost",
            value=date.today()
        )

        uploaded_image = st.file_uploader(
            "Upload Item Image",
            type=["jpg", "jpeg", "png"]
        )

        submit = st.form_submit_button("Submit Lost Item")

        if submit:

            if not item_name.strip() or not location.strip():

                st.error("Please enter Item Name and Location.")

            else:

                image_path = save_image(uploaded_image)

                insert_lost_item(
                    item_name,
                    category,
                    description,
                    location,
                    str(item_date),
                    image_path
                )

                st.success("Lost Item saved successfully!")


# ---------------- REPORT FOUND ITEM ----------------

elif st.session_state.page == "Report Found Item":

    st.subheader("🎒 Report Found Item")

    st.write("Enter the details of the item you found.")

    with st.form("found_form"):

        item_name = st.text_input("Item Name")

        category = st.selectbox(
            "Category",
            [
                "Electronics",
                "Accessories",
                "Books",
                "Clothing",
                "Documents",
                "Other"
            ]
        )

        description = st.text_area("Description")

        location = st.text_input("Found Location")

        item_date = st.date_input(
            "Date Found",
            value=date.today()
        )

        uploaded_image = st.file_uploader(
            "Upload Item Image",
            type=["jpg", "jpeg", "png"]
        )

        submit = st.form_submit_button("Submit Found Item")

        if submit:

            if not item_name.strip() or not location.strip():

                st.error("Please enter Item Name and Location.")

            else:

                image_path = save_image(uploaded_image)

                insert_found_item(
                    item_name,
                    category,
                    description,
                    location,
                    str(item_date),
                    image_path
                )

                st.success("Found Item saved successfully!")


# ---------------- VIEW SAVED RECORDS ----------------

elif st.session_state.page == "View Records":

    st.subheader("📋 Saved Records")

    lost_items = get_lost_items()

    found_items = get_found_items()

    st.markdown("### 📦 Lost Items")

    if lost_items:

        for item in lost_items:

            with st.container(border=True):

                st.write(f"**Item Name:** {item[1]}")
                st.write(f"**Category:** {item[2]}")
                st.write(f"**Description:** {item[3]}")
                st.write(f"**Location:** {item[4]}")
                st.write(f"**Date:** {item[5]}")

                if item[6] and os.path.exists(item[6]):
                    st.image(item[6], width=180)

    else:

        st.info("No lost items found.")


    st.markdown("### 🎒 Found Items")

    if found_items:

        for item in found_items:

            with st.container(border=True):

                st.write(f"**Item Name:** {item[1]}")
                st.write(f"**Category:** {item[2]}")
                st.write(f"**Description:** {item[3]}")
                st.write(f"**Location:** {item[4]}")
                st.write(f"**Date:** {item[5]}")

                if item[6] and os.path.exists(item[6]):
                    st.image(item[6], width=180)

    else:

        st.info("No found items found.")


# ---------------- AI MATCHING ----------------

elif st.session_state.page == "AI Matching":

    st.subheader("🤖 AI-Based Item Matching")

    st.write(
        "Our AI system compares lost and found item details "
        "to identify possible matches."
    )

    st.markdown("---")

    if st.button("🔍 Find Matching Items"):

        lost_items = get_lost_items()

        found_items = get_found_items()

        if not lost_items:

            st.warning("No lost items available.")

        elif not found_items:

            st.warning("No found items available.")

        else:

            try:

                matches = match_items(
                    lost_items,
                    found_items
                )

                if matches:

                    st.success(
                        f"{len(matches)} possible match(es) found!"
                    )

                    for index, match in enumerate(matches):

                        lost = match["lost_item"]
                        found = match["found_item"]
                        score = match["similarity"]

                        st.markdown("---")

                        st.subheader(
                            f"Possible Match #{index + 1}"
                        )

                        col1, col2 = st.columns(2)

                        with col1:

                            st.info("📦 Lost Item")

                            st.write(f"**Name:** {lost[1]}")
                            st.write(f"**Category:** {lost[2]}")
                            st.write(f"**Description:** {lost[3]}")
                            st.write(f"**Location:** {lost[4]}")

                            if lost[6] and os.path.exists(lost[6]):
                                st.image(lost[6], width=180)

                        with col2:

                            st.success("🎒 Found Item")

                            st.write(f"**Name:** {found[1]}")
                            st.write(f"**Category:** {found[2]}")
                            st.write(f"**Description:** {found[3]}")
                            st.write(f"**Location:** {found[4]}")

                            if found[6] and os.path.exists(found[6]):
                                st.image(found[6], width=180)

                        st.metric(
                            "Text Similarity Score",
                            f"{score}%"
                        )

                else:

                    st.warning(
                        "No possible matches found. "
                        "Try adding more item details."
                    )

            except ValueError:

                st.error(
                    "Matching could not be performed. "
                    "Please add meaningful text in item details."
                )

            except Exception as error:

                st.error(f"Matching Error: {error}")


# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    "<center>AI-Based Lost and Found Matching System</center>",
    unsafe_allow_html=True
)
