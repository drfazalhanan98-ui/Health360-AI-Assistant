
import os
import streamlit as st
from groq import Groq

# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="Health360 AI Assistant",
    page_icon="🩺",
    layout="wide"
)

# ---------------- API CONFIGURATION ----------------
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

# ---------------- APPLICATION DESIGN ----------------
st.title("🩺 Health360 AI Assistant")
st.subheader("Your AI-powered health information and wellness companion")

st.info(
    "Health360 provides general health education and wellness information. "
    "It does not diagnose diseases, prescribe medicines, or replace a qualified "
    "healthcare professional."
)

# ---------------- SAFETY NOTICE ----------------
with st.expander("🚨 Important health and emergency notice"):
    st.warning(
        "If someone has severe chest pain, difficulty breathing, signs of stroke, "
        "unconsciousness, severe bleeding, or another potentially life-threatening "
        "problem, seek emergency medical care immediately. Do not wait for an AI response."
    )

# ---------------- SIDEBAR ----------------
st.sidebar.title("Health360 Menu")

section = st.sidebar.radio(
    "Choose a service",
    [
        "Health Information Assistant",
        "Nutrition & Healthy Lifestyle",
        "Fitness & Physical Activity",
        "Mental Health Awareness",
        "Health Goals & Planning",
        "Medication Information",
        "About Health360"
    ]
)

st.sidebar.caption("Health education • Wellness • Prevention")

# ---------------- AI FUNCTION ----------------
def ask_health_ai(question, context=""):
    if not api_key:
        return "API key is missing. Please configure GROQ_API_KEY in Streamlit Secrets."

    try:
        client = Groq(api_key=api_key)

        system_prompt = """
You are Health360, a responsible AI health information and wellness assistant.

Your responsibilities:
1. Provide understandable, evidence-informed general health education.
2. Explain health topics in simple language.
3. Support healthy lifestyle, nutrition, physical activity and prevention.
4. Consider the user's country and local context when relevant.
5. Support English and Urdu when requested.
6. Encourage consultation with qualified healthcare professionals.

STRICT SAFETY RULES:
- Never diagnose a person or claim certainty about a disease.
- Never prescribe medicines or recommend starting, stopping, or changing doses.
- Do not replace a doctor, pharmacist, psychologist, or other qualified professional.
- Do not claim to have examined the user or reviewed medical records.
- For potentially serious symptoms, advise prompt professional assessment.
- For emergency warning signs, advise immediate emergency medical care.
- Do not invent medical facts, references, or clinical guidelines.
- Explain uncertainty and limitations clearly.
- Protect privacy and discourage sharing names, phone numbers, addresses,
  identity numbers, or other unnecessary personal information.

For medication questions, provide general educational information only.
Do not recommend a personalized medicine or dosage.

Keep answers organized, clear, respectful and practical.
"""

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": context + "\n\n" + question}
            ],
            temperature=0.4,
            max_tokens=1500
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Unable to generate a response right now. Please try again. Technical details: {str(e)}"


# ---------------- SECTION 1 ----------------
if section == "Health Information Assistant":

    st.header("💬 Ask a Health Question")

    st.write(
        "Ask general questions about health, common conditions, prevention, "
        "healthy habits and healthcare awareness."
    )

    language = st.selectbox(
        "Preferred language",
        ["English", "Urdu"]
    )

    question = st.text_area(
        "Write your health question",
        placeholder="Example: What are common ways to prevent seasonal flu?",
        height=130
    )

    if st.button("Get Health Information", type="primary"):
        if question.strip():
            context = f"Please respond in {language}."
            with st.spinner("Preparing health information..."):
                answer = ask_health_ai(question, context)

            st.markdown("### Health360 Response")
            st.write(answer)
        else:
            st.warning("Please enter a question first.")


# ---------------- SECTION 2 ----------------
elif section == "Nutrition & Healthy Lifestyle":

    st.header("🥗 Nutrition & Healthy Lifestyle")

    age_group = st.selectbox(
        "Age group",
        ["Under 18", "18–30", "31–45", "46–60", "Above 60"]
    )

    goal = st.selectbox(
        "Your general wellness goal",
        [
            "Balanced nutrition",
            "Healthy eating habits",
            "Understanding food groups",
            "Healthy hydration",
            "Family nutrition",
            "General wellness"
        ]
    )

    dietary_preference = st.selectbox(
        "Dietary preference",
        ["No specific preference", "Vegetarian", "Vegan", "Other"]
    )

    if st.button("Create Nutrition Guidance"):
        prompt = f"""
Provide general nutrition education.
Age group: {age_group}
Wellness goal: {goal}
Dietary preference: {dietary_preference}

Give practical, affordable and culturally appropriate suggestions,
including Pakistani food examples where suitable.
Do not prescribe a medical diet.
"""
        with st.spinner("Preparing nutrition guidance..."):
            answer = ask_health_ai(prompt)

        st.markdown("### Your Nutrition Guidance")
        st.write(answer)


# ---------------- SECTION 3 ----------------
elif section == "Fitness & Physical Activity":

    st.header("🏃 Fitness & Physical Activity")

    activity_level = st.selectbox(
        "Current activity level",
        ["Mostly inactive", "Lightly active", "Moderately active", "Very active"]
    )

    activity_goal = st.selectbox(
        "Your fitness interest",
        [
            "Walking",
            "General physical activity",
            "Flexibility",
            "Strength and fitness education",
            "Daily movement habits"
        ]
    )

    available_time = st.selectbox(
        "Time available per day",
        ["10 minutes", "20 minutes", "30 minutes", "45 minutes", "60 minutes"]
    )

    if st.button("Generate Fitness Guidance"):
        prompt = f"""
Provide general physical activity education.
Activity level: {activity_level}
Interest: {activity_goal}
Available time: {available_time}

Suggest a gradual, realistic activity routine.
Include basic safety precautions and advise medical consultation
before starting exercise if the person has relevant health concerns.
"""
        with st.spinner("Preparing fitness guidance..."):
            answer = ask_health_ai(prompt)

        st.markdown("### Your Fitness Guidance")
        st.write(answer)


# ---------------- SECTION 4 ----------------
elif section == "Mental Health Awareness":

    st.header("🧠 Mental Health Awareness")

    st.write(
        "Learn about emotional wellbeing, stress management, "
        "sleep, resilience and seeking professional support."
    )

    topic = st.selectbox(
        "Select a topic",
        [
            "Stress management",
            "Emotional wellbeing",
            "Healthy sleep habits",
            "Work-life balance",
            "Building resilience",
            "Mental health awareness",
            "Supporting someone experiencing emotional distress"
        ]
    )

    if st.button("Explore Mental Wellbeing"):
        prompt = f"""
Explain the topic: {topic}

Provide general mental health education, practical self-care suggestions,
and signs that professional support may be useful.
Do not diagnose mental health conditions.
If someone may be in immediate danger or at risk of self-harm,
encourage immediate local emergency or crisis support.
"""
        with st.spinner("Preparing information..."):
            answer = ask_health_ai(prompt)

        st.markdown("### Mental Wellbeing Guidance")
        st.write(answer)

    st.warning(
        "This section is educational, not a substitute for psychological "
        "or psychiatric care. If you are in immediate danger, seek emergency help."
    )


# ---------------- SECTION 5 ----------------
elif section == "Health Goals & Planning":

    st.header("🎯 Personal Wellness Goals")

    goals = st.multiselect(
        "Select your wellness goals",
        [
            "Improve sleep routine",
            "Drink adequate water",
            "Walk regularly",
            "Eat balanced meals",
            "Reduce sedentary time",
            "Manage everyday stress",
            "Build consistent healthy habits"
        ]
    )

    timeframe = st.selectbox(
        "Planning period",
        ["One week", "One month", "Three months"]
    )

    if st.button("Build My Wellness Plan"):
        if goals:
            prompt = f"""
Create a realistic general wellness habit plan.

Goals: {", ".join(goals)}
Planning period: {timeframe}

Provide:
1. A practical action plan.
2. Small daily habits.
3. A weekly self-review checklist.
4. Ways to monitor progress.

Avoid medical treatment recommendations.
"""
            with st.spinner("Building your wellness plan..."):
                answer = ask_health_ai(prompt)

            st.markdown("### Your Wellness Plan")
            st.write(answer)
        else:
            st.warning("Please select at least one goal.")


# ---------------- SECTION 6 ----------------
elif section == "Medication Information":

    st.header("💊 General Medication Information")

    st.warning(
        "Health360 does not prescribe medicines, recommend doses, "
        "or tell you to start, stop or change medication."
    )

    medicine = st.text_input(
        "Enter a medicine name for general educational information",
        placeholder="Enter medicine name"
    )

    if st.button("Explain Medicine Information"):
        if medicine.strip():
            prompt = f"""
Provide general educational information about: {medicine}

Explain, where reliable information is available:
- What the medicine is generally used for.
- Its general category.
- Common safety considerations.
- Why a pharmacist or doctor should be consulted.
- Important limitations and uncertainties.

Do not provide personalized dosage instructions.
Do not advise starting, stopping or changing treatment.
Do not assume the user should take this medicine.
"""
            with st.spinner("Preparing general medicine information..."):
                answer = ask_health_ai(prompt)

            st.markdown("### General Medicine Information")
            st.write(answer)
        else:
            st.warning("Please enter a medicine name.")


# ---------------- SECTION 7 ----------------
elif section == "About Health360":

    st.header("🌍 About Health360 AI")

    st.markdown("""
    **Health360 AI Assistant** is an AI-powered health education
    and wellness information platform.

    ### Main features
    - General health information
    - Nutrition and healthy lifestyle education
    - Fitness and physical activity guidance
    - Mental health awareness
    - Personal wellness goal planning
    - General medication information

    ### Our vision
    To make understandable and responsible health education
    more accessible to communities.

    ### Important limitations
    Health360 is not a medical device, diagnostic system, emergency
    service or substitute for professional healthcare.

    It does not provide medical diagnosis, prescriptions or
    individualized treatment decisions.
    """)

# ---------------- FOOTER ----------------
st.divider()

st.caption(
    "Health360 AI Assistant | Educational and wellness support | "
    "Always consult qualified healthcare professionals for medical decisions."
)
