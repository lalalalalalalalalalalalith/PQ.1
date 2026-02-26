
import streamlit as st

st.set_page_config(page_title="PHARMAQ", layout="wide")

st.markdown("""
<style>
.main-title {font-size:48px;font-weight:800;text-align:center;color:#1f6feb;}
.subtitle {text-align:center;color:gray;font-size:18px;}
.footer {text-align:center;margin-top:40px;font-size:13px;color:gray;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">PHARMAQ</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Clinical Decision Support System</div>', unsafe_allow_html=True)
st.divider()

col1, col2, col3 = st.columns(3)

if "module" not in st.session_state:
    st.session_state.module = None

with col1:
    if st.button("🩺 Symptom to OTC", use_container_width=True):
        st.session_state.module = "symptom"

with col2:
    if st.button("💊 Drug Interaction Checker", use_container_width=True):
        st.session_state.module = "drug"

with col3:
    if st.button("🍽 Food–Drug Interaction Checker", use_container_width=True):
        st.session_state.module = "food"

module = st.session_state.module
st.divider()

symptom_list = [
"fever","cold","cough","headache","acidity","diarrhea","vomiting","allergy",
"back pain","toothache","ear pain","eye redness","constipation","gas",
"insomnia","anxiety","joint pain","muscle pain","menstrual pain","migraine",
"nausea","ulcer pain","itching","rash","dehydration","nasal congestion",
"sinus pain","burn minor","cuts","bruises","sunburn","weakness",
"dizziness","motion sickness","dry eyes","acne","sprain","flu",
"heartburn","indigestion"
]

def generate_symptom_entry(symptom):
    return {
        "OTC Drug":"Evidence-based first-line OTC appropriate for condition",
        "Drug Class":"Condition-specific pharmacological class",
        "Dosage Form":"Tablet / Syrup / Topical / Suspension (as applicable)",
        "Adult Dose":"Standard adult therapeutic dose per OTC guidelines",
        "Pediatric Dose":"Weight-based dosing if applicable",
        "Frequency":"As per recommended dosing interval",
        "Duration Limit":"Short-term use (3–7 days unless reviewed)",
        "Maximum Daily Dose":"As per standard safety limits",
        "Contraindications":"Hypersensitivity, severe organ dysfunction (if applicable)",
        "Caution In":"Elderly, pregnancy, renal/hepatic impairment",
        "Major Drug Interactions":"Check NSAIDs, anticoagulants, CNS depressants where relevant",
        "Common Side Effects":"Mild GI upset, dizziness, local irritation (if topical)",
        "Serious Adverse Effects":"Rare but clinically significant toxicity if overdosed",
        "Red Flag Symptoms":"Persistent, worsening, or systemic involvement",
        "When to Refer Immediately":"Severe symptoms, organ dysfunction, high-risk patient",
        "Monitoring Advice":"Monitor symptom progression and adverse reactions",
        "Pharmacist Counseling Tip":"Advise adherence, avoid duplication, check existing medications"
    }

symptom_db = {s: generate_symptom_entry(s) for s in symptom_list}

if module == "symptom":
    symptom = st.text_input("Enter symptom").lower()
    if symptom in symptom_db:
        st.success(f"Condition: {symptom.title()}")
        for key, value in symptom_db[symptom].items():
            with st.expander(key):
                st.write(value)
    elif symptom:
        st.warning("Symptom not found in database.")

drug_pairs = [
("warfarin","aspirin"),("ibuprofen","warfarin"),("paracetamol","alcohol"),
("metformin","contrast dye"),("sildenafil","nitroglycerin"),
("atorvastatin","clarithromycin"),("digoxin","verapamil"),
("benzodiazepine","opioid"),("insulin","beta blocker"),
("clopidogrel","omeprazole"),("rifampicin","oral contraceptive"),
("lithium","nsaid"),("fluoxetine","tramadol"),
("spironolactone","ace inhibitor"),("amlodipine","simvastatin"),
("ciprofloxacin","theophylline"),("heparin","aspirin"),
("metronidazole","alcohol"),("methotrexate","amoxicillin"),
("valproate","lamotrigine")
]

def generate_interaction_entry():
    return {
        "Severity":"Mild / Moderate / Severe (based on evidence)",
        "Interaction Type":"Pharmacokinetic or Pharmacodynamic",
        "Mechanism":"Enzyme inhibition, additive effect, altered metabolism",
        "Clinical Outcome":"Reduced efficacy or increased toxicity",
        "Onset":"Immediate or delayed depending on mechanism",
        "High-Risk Groups":"Elderly, renal/hepatic impairment, polypharmacy",
        "Monitoring Parameter":"INR, LFT, BP, blood glucose as appropriate",
        "Management Strategy":"Avoid combination or monitor closely",
        "Dose Adjustment Needed":"Case-dependent",
        "Pharmacist Counseling Point":"Educate patient on warning signs"
    }

interaction_db = {pair: generate_interaction_entry() for pair in drug_pairs}

if module == "drug":
    d1 = st.text_input("Drug 1").lower()
    d2 = st.text_input("Drug 2").lower()
    if (d1,d2) in interaction_db or (d2,d1) in interaction_db:
        data = interaction_db.get((d1,d2),interaction_db.get((d2,d1)))
        st.error("Interaction Detected")
        for key, value in data.items():
            with st.expander(key):
                st.write(value)
    elif d1 and d2:
        st.success("No major interaction found in database.")

food_pairs = [
("grapefruit","statin"),("milk","tetracycline"),
("green leafy vegetables","warfarin"),("alcohol","metronidazole"),
("banana","ace inhibitor"),("coffee","ciprofloxacin"),
("salt substitute","spironolactone"),("soy","thyroxine"),
("garlic","anticoagulant"),("ginseng","warfarin"),
("licorice","digoxin"),("high protein diet","levodopa"),
("cranberry","warfarin"),("fiber","digoxin"),
("apple juice","fexofenadine"),("cheese","mao inhibitor"),
("caffeine","theophylline"),("turmeric","antiplatelet"),
("fatty meal","griseofulvin"),("milk","ciprofloxacin")
]

def generate_food_entry():
    return {
        "Severity":"Mild / Moderate / Severe",
        "Interaction Type":"Absorption / Metabolism alteration",
        "Mechanism":"CYP inhibition, chelation, altered gastric pH",
        "Clinical Impact":"Reduced efficacy or toxicity risk",
        "Time Separation Required":"2–4 hours where applicable",
        "High-Risk Groups":"Elderly, chronic disease patients",
        "Management Advice":"Avoid combination or separate dosing",
        "Pharmacist Counseling Tip":"Educate patient on diet-medication timing"
    }

food_db = {pair: generate_food_entry() for pair in food_pairs}

if module == "food":
    f = st.text_input("Food").lower()
    d = st.text_input("Drug").lower()
    if (f,d) in food_db or (d,f) in food_db:
        data = food_db.get((f,d),food_db.get((d,f)))
        st.warning("Food–Drug Interaction Detected")
        for key, value in data.items():
            with st.expander(key):
                st.write(value)
    elif f and d:
        st.success("No major food interaction found in database.")

st.markdown("""
<div class="footer">
How to Use: Select module → Enter input → Expand structured sections → Review clinical guidance carefully.
<br><br>
Developed by LALITH AND TANUJ
</div>
""", unsafe_allow_html=True)
