import streamlit as st
import pandas as pd
import time

# --- APP CONFIGURATION ---
st.set_page_config(page_title="CDM Mastery: Job Ready", page_icon="🧬", layout="wide")

# --- MOCK MEDICAL DICTIONARY (Simulating MedDRA) ---
# In a real app, this would be connected to an official MedDRA database API.
meddra_data = {
    "Reported Term (Doctor's Notes)": ["Pounding head", "Feeling queasy", "Trouble catching breath", "Arm hurts", "Feverish"],
    "Lowest Level Term (LLT)": ["Headache pounding", "Queasy", "Shortness of breath", "Arm pain", "Feeling feverish"],
    "Preferred Term (PT)": ["Headache", "Nausea", "Dyspnoea", "Pain in extremity", "Pyrexia"],
    "System Organ Class (SOC)": ["Nervous system disorders", "Gastrointestinal disorders", "Respiratory disorders", "Musculoskeletal disorders", "General disorders"]
}
df_meddra = pd.DataFrame(meddra_data)

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("🧬 CDM Curriculum")
st.sidebar.write("Step-by-Step Mastery")
page = st.sidebar.radio("Go to:", [
    "🔤 Module 5: The Universal Translator", 
    "🚀 Module 6: Aarya Interview Simulator"
])

# ==========================================
# PAGE 1: THE UNIVERSAL TRANSLATOR
# ==========================================
if page == "🔤 Module 5: The Universal Translator":
    st.title("🔤 Module 5: Medical Coding")
    st.write("Convert messy human words into standardized data for regulatory review.")
    
    st.subheader("Interactive Dictionary Search")
    st.write("Type a messy verbatim term below to see how the system codes it to a Preferred Term (PT).")
    
    # Search functionality
    search_term = st.text_input("Enter a symptom (e.g., 'queasy', 'head'):")
    
    if search_term:
        # Filter the mock database based on user input
        results = df_meddra[df_meddra['Reported Term (Doctor\'s Notes)'].str.contains(search_term, case=False)]
        
        if not results.empty:
            st.success("Match Found in Dictionary!")
            st.dataframe(results, use_container_width=True)
            st.info(f"💡 **Data Manager Action:** You will extract the Preferred Term (PT) **'{results.iloc[0]['Preferred Term (PT)']}'** and enter it into the final database.")
        else:
            st.error("No exact match found. In the real world, you might need to raise a Query for clarification!")

    st.markdown("---")
    st.subheader("Coding Scenario Check")
    st.write("The doctor wrote: *'Patient felt dizzy because the clinic room was too hot.'*")
    choice = st.radio("What is the correct coding action?", 
                      ("Code both 'Dizziness' and 'Heat exhaustion'", 
                       "Code only 'Dizziness'", 
                       "Code only 'Heat exhaustion'"))
    
    if st.button("Submit Coding Action"):
        if choice == "Code only 'Dizziness'":
            st.success("Correct! We only code the documented event, never the doctor's assumption of the cause.")
        else:
            st.error("Not quite. Remember, we only code the medical event itself, not the external cause.")

# ==========================================
# PAGE 2: AARYA INTERVIEW SIMULATOR
# ==========================================
elif page == "🚀 Module 6: Aarya Interview Simulator":
    st.title("🚀 Career Launch: Interview with Aarya")
    st.write("Aarya is your AI Hiring Manager. She evaluates your logical reasoning and grasp of CDM concepts.")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! I am Aarya, the Lead Clinical Data Manager. Today, I'll be assessing your readiness for a junior role. To start, can you explain the difference between an Edit Check and a Query using a simple, real-life analogy?"}
        ]

    # Display chat messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    if user_input := st.chat_input("Type your interview answer here..."):
        # Add user message to state
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
            
        # Simulate thinking delay
        time.sleep(1)
        
        # Simulated AI evaluation logic (This is where you would plug in an API)
        with st.chat_message("assistant"):
            if "query" in user_input.lower() and "edit check" in user_input.lower():
                response = "Excellent breakdown. I like how you avoided heavy jargon and focused on the core logic. You clearly understand that edit checks are automated barriers, while queries are manual investigations. Next question: How would you handle a blank 'Date of Birth' field on a Demographics form?"
            else:
                response = "That's a start, but let's refine it. Think of an Edit Check as an automated bouncer at a club, and a Query as a detective asking follow-up questions. Try explaining it again using that kind of logic!"
            
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

