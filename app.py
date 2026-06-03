import streamlit as st

from agent import run_agent


st.set_page_config(
    page_title="AI Discharge Summary Generator",
    layout="centered"
)

st.title("AI Discharge Summary Generator")


uploaded_file = st.file_uploader(
    "Upload Patient PDF",
    type=["pdf"]
)

if uploaded_file:

    save_path = f"patients/{uploaded_file.name}"

    with open(save_path, "wb") as f:

        f.write(uploaded_file.getbuffer())

    result = run_agent(save_path)

    summary = result["summary"]

    validations = result["validations"]

    conflicts = result["conflicts"]

    with open("outputs/summary.txt", "w") as f:

        f.write(summary)

    st.success("Summary Generated Successfully")

    st.subheader("Generated Summary")

    st.write(summary)

    st.subheader("Validation Checks")

    for item in validations:

        st.success(item)

    st.subheader("Conflict Checks")

    for item in conflicts:

        if item == "No conflicts detected":

            st.success(item)

        else:

            st.error(item)

    st.download_button(
        label="Download Summary",
        data=summary,
        file_name="summary.txt",
        mime="text/plain"
    )