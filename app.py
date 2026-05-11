import streamlit as st
import json
import os
import datetime
import random

# ==========================================
# PAGE CONFIG
# ==========================================
st.set_page_config(
    page_title="Hidden Jewel MVP",
    layout="centered"
)

# ==========================================
# CSS
# ==========================================
def inject_css():
    st.markdown("""
    <style>
    .stApp{
        background-color:#0B0E14;
        color:white;
    }
    .custom-card{
        background:#161B22;
        padding:20px;
        border-radius:10px;
        border:1px solid #30363D;
        margin-bottom:15px;
    }
    .passed{
        color:#10B981;
        font-weight:bold;
    }
    .locked{
        color:gray;
    }
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# DATABASE FUNCTIONS
# ==========================================
def read_json(file):
    if not os.path.exists(file):
        return {}
    with open(file, "r") as f:
        return json.load(f)

def write_json(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)

def init_db():
    today = str(datetime.date.today())
    if not os.path.exists("users.json"):
        write_json("users.json", [
            {"name":"System Admin","email":"admin@hj.com","username":"admin","password":"123","role":"admin","date":today},
            {"name":"Professor Alan","email":"prof@hj.com","username":"prof","password":"123","role":"professor","date":today},
            {"name":"Student Juan","email":"student@hj.com","username":"student","password":"123","role":"student","course":"BSCS","understanding_level":"Beginner","date":today}
        ])
    if not os.path.exists("rules.json"):
        write_json("rules.json", {"max_attempts":3, "passing_score_percentage":70, "show_basic_hint_attempt":2, "show_detailed_hint_attempt":3, "allow_retry":True})
    if not os.path.exists("progress.json"):
        write_json("progress.json", {})
    if not os.path.exists("questions.json"):
        write_json("questions.json", {
            "Beginner - If-Else Basics": [
                {"question":"x = 10\nif x > 5:\n print('A')", "options":["A","B","Error"], "answer":"A", "basic_hint":"10 is greater than 5.", "detailed_hint":"Condition becomes True.", "explain":"Since 10 is greater than 5, A is printed."},
                {"question":"if 2 > 5:\n print('Yes')\nelse:\n print('No')", "options":["Yes","No"], "answer":"No", "basic_hint":"2 is smaller.", "detailed_hint":"False condition goes to else.", "explain":"2 is not greater than 5."},
                {"question":"Can if exist without else?", "options":["Yes","No"], "answer":"Yes", "basic_hint":"Else is optional.", "detailed_hint":"Standalone if is valid.", "explain":"Python allows if without else."},
                {"question":"x = 4\nif x % 2 == 0:\n print('Even')", "options":["Even","Odd"], "answer":"Even", "basic_hint":"4 divided by 2 leaves 0.", "detailed_hint":"% checks remainder.", "explain":"4 is divisible by 2."},
                {"question":"Which keyword adds another condition?", "options":["elif","repeat","loop"], "answer":"elif", "basic_hint":"Means else-if.", "detailed_hint":"Python uses elif.", "explain":"elif adds another condition."}
            ],
            "Intermediate - Loops": [
                {"question":"for i in range(3):\n print(i)", "options":["0 1 2","1 2 3","0 1 2 3"], "answer":"0 1 2", "basic_hint":"range starts at 0.", "detailed_hint":"Stops before 3.", "explain":"range(3) gives 0,1,2."},
                {"question":"Which keyword stops a loop?", "options":["break","continue","stop"], "answer":"break", "basic_hint":"Stops loop fully.", "detailed_hint":"Terminates loop.", "explain":"break exits loop."},
                {"question":"Which loop runs while condition is True?", "options":["while","for","repeat"], "answer":"while", "basic_hint":"Think repeating while true.", "detailed_hint":"Python uses while.", "explain":"while loop continues until False."},
                {"question":"What does continue do?", "options":["Skip iteration","Stop loop","Restart"], "answer":"Skip iteration", "basic_hint":"Skips something.", "detailed_hint":"Moves to next cycle.", "explain":"continue skips current iteration."},
                {"question":"for x in 'Hi':\n print(x)", "options":["Hi","H i","Error"], "answer":"H i", "basic_hint":"String loops characters.", "detailed_hint":"Prints each character separately.", "explain":"Loop prints H then i."}
            ],
            "Advanced - Logic & Problem Solving": [
                {"question":"x = 5\nx += 3\nprint(x)", "options":["8","5","3"], "answer":"8", "basic_hint":"+= adds value.", "detailed_hint":"5 + 3 = 8.", "explain":"x becomes 8."},
                {"question":"How check odd number?", "options":["num % 2 == 1","num % 2 == 0","num / 2"], "answer":"num % 2 == 1", "basic_hint":"Use modulo.", "detailed_hint":"Odd leaves remainder 1.", "explain":"Modulo checks remainder."},
                {"question":"x = 10\ny = 20\nprint(x if x > y else y)", "options":["10","20","Error"], "answer":"20", "basic_hint":"Find larger value.", "detailed_hint":"20 is larger.", "explain":"Condition false so y prints."},
                {"question":"total = 0\nfor i in [1,2,3]:\n total += i\nprint(total)", "options":["6","3","0"], "answer":"6", "basic_hint":"Add all values.", "detailed_hint":"1+2+3.", "explain":"Loop accumulates numbers."},
                {"question":"Which operator compares equality?", "options":["==","=","!="], "answer":"==", "basic_hint":"Double equals.", "detailed_hint":"Comparison operator.", "explain":"== compares values."}
            ]
        })

init_db()

# ==========================================
# NAVIGATION & SESSION
# ==========================================
def change_page(page):
    st.session_state.page = page
    st.rerun()

if "page" not in st.session_state:
    st.session_state.page = "Login"
if "user" not in st.session_state:
    st.session_state.user = None
if "quiz" not in st.session_state:
    st.session_state.quiz = None
if "confirm_logout" not in st.session_state:
    st.session_state.confirm_logout = False

# ==========================================
# SIDEBAR
# ==========================================
def sidebar():
    if st.session_state.user:
        st.sidebar.title("Hidden Jewel")
        st.sidebar.write(f"**User:** {st.session_state.user['name']}")
        st.sidebar.write(f"**Role:** {st.session_state.user['role'].capitalize()}")
        
        if st.sidebar.button("Dashboard"):
            change_page("Dashboard")
            
        st.sidebar.write("---")
        
        # LOGOUT CONFIRMATION LOGIC
        if not st.session_state.confirm_logout:
            if st.sidebar.button("Logout"):
                st.session_state.confirm_logout = True
                st.rerun()
        else:
            st.sidebar.warning("Are you sure you want to logout?")
            col1, col2 = st.sidebar.columns(2)
            if col1.button("Yes"):
                st.session_state.user = None
                st.session_state.quiz = None
                st.session_state.confirm_logout = False
                change_page("Login")
            if col2.button("No"):
                st.session_state.confirm_logout = False
                st.rerun()

# ==========================================
# LOGIN / REGISTER
# ==========================================
def login_register():
    st.title("Hidden Jewel")
    choice = st.radio("Menu", ["Login","Register"], horizontal=True)
    
    if choice == "Login":
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            users = read_json("users.json")
            for user in users:
                if user["username"] == username and user["password"] == password:
                    st.session_state.user = user
                    change_page("Dashboard")
            st.error("Invalid Login")
    else:
        acc_type = st.selectbox("Account Type", ["Student","Professor"])
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        
        course, level = "", ""
        if acc_type == "Student":
            course = st.text_input("Course")
            level = st.selectbox("Level", ["Beginner","Intermediate","Advanced"])

        if st.button("Create Account"):
            users = read_json("users.json")
            if any(u["username"] == username for u in users):
                st.error("Username Exists")
            else:
                new_user = {"name":name, "email":email, "username":username, "password":password, "role":acc_type.lower(), "date":str(datetime.date.today())}
                if acc_type == "Student":
                    new_user.update({"course":course, "understanding_level":level})
                users.append(new_user)
                write_json("users.json", users)
                st.success("Account Created! You can now login.")

# ==========================================
# STUDENT DASHBOARD
# ==========================================
def student_dashboard():
    st.title("Learning Modules")
    user = st.session_state.user
    progress = read_json("progress.json").get(user["username"], {})
    
    questions_db = read_json("questions.json")
    modules = list(questions_db.keys())
    
    completed = sum(1 for m in modules if progress.get(m, {}).get("passed", False))
    st.progress(completed / len(modules) if modules else 0)
    st.write(f"Modules Completed: {completed}/{len(modules)}")

    for i, mod in enumerate(modules):
        unlocked = True if i == 0 else progress.get(modules[i-1], {}).get("passed", False)
        
        with st.container():
            st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
            col1, col2 = st.columns([3,1])
            col1.markdown(f"### {mod}")
            
            if unlocked:
                if progress.get(mod, {}).get("passed", False):
                    col1.markdown("<span class='passed'>✅ PASSED</span>", unsafe_allow_html=True)
                
                if col2.button("Start Quiz", key=f"btn_{mod}"):
                    module_questions = questions_db[mod].copy()
                    random.shuffle(module_questions)
                    selected_questions = module_questions[:5] # Makes sure it's 5 questions
                    
                    st.session_state.quiz = {
                        "module": mod,
                        "questions": selected_questions,
                        "q_index": 0,
                        "attempts": 1,
                        "score": 0,
                        "state": "answering"
                    }
                    change_page("Quiz")
            else:
                col1.markdown("<span class='locked'>🔒 LOCKED (Complete previous module)</span>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# QUIZ ENGINE
# ==========================================
def run_quiz():
    quiz = st.session_state.quiz
    questions = quiz["questions"]
    rules = read_json("rules.json")

    if quiz["q_index"] >= len(questions):
        st.title("🎊 Module Complete")
        score, total = quiz["score"], len(questions)
        percent = (score / total) * 100
        passed = percent >= rules["passing_score_percentage"]

        st.metric("Final Score", f"{score}/{total}", f"{percent:.0f}%")
        if passed: st.success("Congratulations! You passed.")
        else: st.error("You didn't pass this time. Keep practicing!")

        # Save Progress
        progress = read_json("progress.json")
        uname = st.session_state.user["username"]
        if uname not in progress: progress[uname] = {}
        progress[uname][quiz["module"]] = {"score":score, "total":total, "passed":passed}
        write_json("progress.json", progress)

        if st.button("Return to Dashboard"): change_page("Dashboard")
        return

    idx = quiz["q_index"]
    q = questions[idx]
    st.write(f"### Question {idx+1} of {len(questions)}")
    st.code(q["question"])

    if quiz["state"] == "answering":
        if quiz["attempts"] > 1:
            attempts_left = rules["max_attempts"] - quiz["attempts"] + 1
            st.error(f"❌ Incorrect. You have {attempts_left} attempt(s) left.")

        ans = st.radio("Select your answer:", q["options"], key=f"q{idx}_a{quiz['attempts']}")
        
        if st.button("Submit Answer"):
            if ans == q["answer"]:
                quiz["state"] = "correct"
                if quiz["attempts"] == 1: 
                    quiz["score"] += 1 
            else:
                quiz["attempts"] += 1
                if quiz["attempts"] > rules["max_attempts"]:
                    quiz["state"] = "failed"
            st.rerun()

        # Rule-based Hints
        if quiz["attempts"] == rules["show_basic_hint_attempt"]:
            st.warning(f"💡 Hint: {q['basic_hint']}")
        elif quiz["attempts"] >= rules["show_detailed_hint_attempt"]:
            st.info(f"🔍 Detailed Hint: {q['detailed_hint']}")

    elif quiz["state"] in ["correct", "failed"]:
        if quiz["state"] == "correct": 
            st.success("✨ Correct!")
        else: 
            st.error(f"❌ Out of attempts. The correct answer was: {q['answer']}")
        
        st.info(f"**Explanation:** {q['explain']}")
        if st.button("Next Question"):
            quiz["q_index"] += 1
            quiz["attempts"] = 1
            quiz["state"] = "answering"
            st.rerun()

# ==========================================
# PROFESSOR PANEL
# ==========================================
def prof_dashboard():
    st.title("Professor Control Panel")
    
    tab1, tab2 = st.tabs(["Manage Questions", "Student Progress"])
    questions = read_json("questions.json")

    with tab1:
        with st.expander("➕ Add New Question"):
            new_mod = st.selectbox("Module", list(questions.keys()))
            new_q = st.text_area("Code Question")
            new_opts = st.text_input("Options (comma separated)")
            new_ans = st.text_input("Correct Answer")
            col1, col2 = st.columns(2)
            b_hint = col1.text_input("Basic Hint")
            d_hint = col2.text_input("Detailed Hint")
            expl = st.text_input("Explanation")
            
            if st.button("Save New Question"):
                questions[new_mod].append({
                    "question": new_q, "options": [x.strip() for x in new_opts.split(",")],
                    "answer": new_ans, "basic_hint": b_hint, "detailed_hint": d_hint, "explain": expl
                })
                write_json("questions.json", questions)
                st.success("Question Added!")
                st.rerun()

        for mod, q_list in questions.items():
            with st.expander(f"Edit {mod}"):
                for i, q in enumerate(q_list):
                    st.markdown(f"**Question {i+1}**")
                    
                    nq = st.text_area("Question", q["question"], key=f"eq_{mod}_{i}")
                    no = st.text_input("Options (comma separated)", ",".join(q["options"]), key=f"eo_{mod}_{i}")
                    na = st.text_input("Answer", q["answer"], key=f"ea_{mod}_{i}")
                    nb = st.text_input("Basic Hint", q["basic_hint"], key=f"eb_{mod}_{i}")
                    nd = st.text_input("Detailed Hint", q["detailed_hint"], key=f"ed_{mod}_{i}")
                    ne = st.text_input("Explanation", q["explain"], key=f"ee_{mod}_{i}")
                    
                    c1, c2 = st.columns(2)
                    if c1.button("💾 Save Changes", key=f"sv_{mod}_{i}"):
                        questions[mod][i] = {
                            "question": nq,
                            "options": [x.strip() for x in no.split(",")],
                            "answer": na,
                            "basic_hint": nb,
                            "detailed_hint": nd,
                            "explain": ne
                        }
                        write_json("questions.json", questions)
                        st.success("Updated!")
                    
                    if c2.button("🗑️ Delete Question", key=f"del_{mod}_{i}"):
                        questions[mod].pop(i)
                        write_json("questions.json", questions)
                        st.warning("Question Deleted")
                        st.rerun()
                    st.write("---")

    with tab2:
        st.subheader("Student Grades")
        users = read_json("users.json")
        progress = read_json("progress.json")
        students = [u for u in users if u["role"] == "student"]
        
        for s in students:
            s_prog = progress.get(s["username"], {})
            passed_count = sum(1 for p in s_prog.values() if p.get("passed"))
            st.write(f"**{s['name']}** ({s['course']}) - Modules Passed: {passed_count}")

# ==========================================
# ADMIN PANEL
# ==========================================
def admin_dashboard():
    st.title("Admin System")
    tab1, tab2 = st.tabs(["Accounts", "System Rules"])

    with tab1:
        users = read_json("users.json")
        for u in users:
            col1, col2 = st.columns([3,1])
            col1.write(f"{u['role'].upper()}: {u['name']} (@{u['username']})")
            if u["username"] != "admin":
                if col2.button("Delete", key=f"admin_del_{u['username']}"):
                    users = [x for x in users if x["username"] != u["username"]]
                    write_json("users.json", users)
                    st.rerun()

    with tab2:
        rules = read_json("rules.json")
        
        new_max_attempts = st.number_input("Max Attempts", value=rules["max_attempts"])
        new_passing_score = st.number_input("Passing Percentage", value=rules["passing_score_percentage"])
        new_basic_hint = st.number_input("Basic Hint Attempt", value=rules["show_basic_hint_attempt"])
        new_detailed_hint = st.number_input("Detailed Hint Attempt", value=rules["show_detailed_hint_attempt"])
        new_allow_retry = st.checkbox("Allow Retry", value=rules.get("allow_retry", True))
        
        if st.button("Update Rules"):
            rules["max_attempts"] = new_max_attempts
            rules["passing_score_percentage"] = new_passing_score
            rules["show_basic_hint_attempt"] = new_basic_hint
            rules["show_detailed_hint_attempt"] = new_detailed_hint
            rules["allow_retry"] = new_allow_retry
            write_json("rules.json", rules)
            st.success("Rules updated successfully!")

# ==========================================
# MAIN EXECUTION
# ==========================================
inject_css()
sidebar()

if st.session_state.page == "Login":
    login_register()
elif st.session_state.page == "Dashboard":
    if st.session_state.user:
        role = st.session_state.user["role"]
        if role == "student": student_dashboard()
        elif role == "professor": prof_dashboard()
        elif role == "admin": admin_dashboard()
    else: change_page("Login")
elif st.session_state.page == "Quiz":
    run_quiz()