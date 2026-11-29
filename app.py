import streamlit as st

st.sidebar.image("ranch", width=150)

st.sidebar.title("Rhanch Mher Layno")
st.sidebar.write("developer")
st.sidebar.write("Learning Python and building projects.")

st.write("Hello how are you!")
st.title(" RANCH Developer Hub")
st.subheader("Learn • Build • Create")
st.header("Rhanch Mher D. Layno")
st.markdown("lets make it Big")
st.subheader("lets make your dream come true")

# ==============================
# NEW FEATURES (ADDED ONLY)
# ==============================

st.divider()

st.title("🚀 My Developer Platform")

# Welcome section
st.write("Welcome to my personal platform!")

# Interactive button
if st.button("Click Me!"):
    st.success("You clicked the button!")

# Information section
st.header("About My Platform")

with st.expander("Click to learn more"):
    st.write("This platform is created using Python and Streamlit.")
    st.write("I am learning how to build websites and applications.")

# My goals
st.header("🎯 My Developer Goals")

goal1 = st.checkbox("Learn Python")
goal2 = st.checkbox("Build a website")
goal3 = st.checkbox("Create my own project")

if goal1 and goal2 and goal3:
    st.balloons()
    st.success("All goals completed!")

# Text input
st.header("💬 Leave a Message")

user_message = st.text_input("Write something here:")

if user_message:
    st.write("Your message:", user_message)

# Footer
st.divider()
st.caption("Created by Ranch | Powered by Python")