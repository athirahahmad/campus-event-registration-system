import streamlit as st
import re
import uuid
import pandas as pd

st.set_page_config(
    page_title="UniSZA Campus Event Registration",
    page_icon="🎓",
    layout="wide"
)

# Event information
EVENTS = {
    "Python Programming Workshop": {
        "fee": 10,
        "capacity": 30,
        "description": "Learn Python programming fundamentals."
    },
    "Career & Internship Fair": {
        "fee": 0,
        "capacity": 100,
        "description": "Explore career opportunities and internships."
    },
    "Cybersecurity Awareness Workshop": {
        "fee": 5,
        "capacity": 40,
        "description": "Learn about online safety and cybersecurity."
    },
    "AI Technology Talk": {
        "fee": 5,
        "capacity": 50,
        "description": "Discover artificial intelligence technology."
    },
    "Network Technology Workshop": {
        "fee": 10,
        "capacity": 30,
        "description": "Explore computer networking concepts."
    }
}

# Store registrations during the active app session
if "registrations" not in st.session_state:
    st.session_state.registrations = []

# Header
st.title("🎓 UniSZA Campus Event Registration System")
st.write("Register for university events easily and conveniently.")

st.divider()

# Navigation
menu = st.sidebar.radio(
    "Navigation",
    ["Home", "Available Events", "Event Registration", "Registration Records"]
)

# HOME
if menu == "Home":
    st.header("Welcome to UniSZA Events!")

    st.write(
        "This system allows UniSZA students to explore campus events "
        "and register for activities."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Available Events", len(EVENTS))
    col2.metric("Total Registrations", len(st.session_state.registrations))
    col3.metric(
        "Registered Students",
        len(set(r["Student ID"] for r in st.session_state.registrations))
    )

    st.subheader("Why use this system?")
    st.write("- Easy event registration")
    st.write("- Student information validation")
    st.write("- Duplicate registration prevention")
    st.write("- Automatic registration ID")
    st.write("- Event capacity checking")


# AVAILABLE EVENTS
elif menu == "Available Events":
    st.header("📅 Available Campus Events")

    for name, details in EVENTS.items():
        registered = sum(
            r["Event"] == name
            for r in st.session_state.registrations
        )

        with st.container(border=True):
            st.subheader(name)
            st.write(details["description"])
            st.write(f"**Registration Fee:** RM{details['fee']:.2f}")
            st.write(f"**Capacity:** {details['capacity']} students")
            st.write(f"**Registered:** {registered}")
            st.progress(min(registered / details["capacity"], 1.0))

            if registered >= details["capacity"]:
                st.error("Registration Full")
            else:
                st.success(f"{details['capacity'] - registered} slots available")


# EVENT REGISTRATION
elif menu == "Event Registration":
    st.header("📝 Student Event Registration")

    with st.form("registration_form"):
        student_name = st.text_input("Full Name")

        student_id = st.text_input(
            "Student ID",
            max_chars=6,
            placeholder="Example: 123456"
        )

        student_email = st.text_input(
            "UniSZA Student Email",
            placeholder="123456@putra.unisza.edu.my"
        )

        selected_event = st.selectbox(
            "Select Event",
            list(EVENTS.keys())
        )

        submitted = st.form_submit_button("Register Now")

        if submitted:

            if not student_name.strip():
                st.error("Please enter your full name.")

            elif not re.fullmatch(r"\d{6}", student_id):
                st.error("Student ID must contain exactly 6 digits.")

            elif not re.fullmatch(
                r"\d{6}@putra\.unisza\.edu\.my",
                student_email.strip(),
                re.IGNORECASE
            ):
                st.error("Please enter a valid UniSZA student email.")

            else:
                duplicate = any(
                    r["Student ID"] == student_id
                    and r["Event"] == selected_event
                    for r in st.session_state.registrations
                )

                registered = sum(
                    r["Event"] == selected_event
                    for r in st.session_state.registrations
                )

                if duplicate:
                    st.error("You have already registered for this event.")

                elif registered >= EVENTS[selected_event]["capacity"]:
                    st.error("Sorry, this event is fully booked.")

                else:
                    registration_id = "REG-" + uuid.uuid4().hex[:8].upper()

                    registration = {
                        "Registration ID": registration_id,
                        "Student Name": student_name.strip(),
                        "Student ID": student_id,
                        "Email": student_email.strip(),
                        "Event": selected_event,
                        "Fee (RM)": EVENTS[selected_event]["fee"]
                    }

                    st.session_state.registrations.append(registration)

                    st.success("Registration successful!")
                    st.write("Your Registration ID:")
                    st.code(registration_id)


# REGISTRATION RECORDS
elif menu == "Registration Records":
    st.header("📊 Registration Records")

    if st.session_state.registrations:

        df = pd.DataFrame(st.session_state.registrations)

        st.dataframe(df, use_container_width=True)

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Registration Records",
            data=csv,
            file_name="unisza_event_registrations.csv",
            mime="text/csv"
        )

    else:
        st.info("No registrations available yet.")

st.divider()

st.caption("UniSZA Campus Event Registration System | Developed using Python and Streamlit")
