
import streamlit as st
import pandas as pd
import plotly.express as px
import json

from services.llm_service import (
    check_ollama,
    generate_content,
    build_prompt,
    build_baseline_prompt
)

from services.evaluator import evaluate_content

from services.database import (
    initialize_database,
    save_generation,
    save_feedback,
    get_generations,
    get_feedback,
    get_generation_by_id
)


# =====================================================
# CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="PlayForge AI | Creative Studio",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()


# =====================================================
# PREMIUM UI DESIGN
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #25164B 0%, transparent 35%),
        radial-gradient(ellipse at 90% 20%, #102C4B 0%, transparent 30%),
        #0B1020;
    color: #F8FAFC;
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #11152A, #17132D);
    border-right: 1px solid #30264F;
}

section[data-testid="stSidebar"] h1 {
    color: #C4B5FD;
    font-weight: 800;
}

/* TEXT */

h1, h2, h3 {
    color: #F8FAFC !important;
    font-weight: 800 !important;
}

p, label, span {
    letter-spacing: 0.1px;
}

/* HERO */

.hero {
    background: linear-gradient(
        120deg,
        #24164B,
        #152C54,
        #302052,
        #142E45
    );
    background-size: 300% 300%;
    animation: gradientMove 10s ease infinite;
    border: 1px solid #6750A4;
    border-radius: 24px;
    padding: 38px;
    margin: 10px 0 30px 0;
    box-shadow: 0 15px 45px #00000040;
}

.hero h1 {
    font-size: 42px;
    margin-bottom: 10px;
}

.hero p {
    color: #D1D5F5;
    font-size: 16px;
}

.tag {
    display: inline-block;
    padding: 7px 15px;
    background: #8B5CF633;
    border: 1px solid #A78BFA;
    color: #DDD6FE;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 15px;
}

/* METRICS */

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #1B2340, #21183E);
    border: 1px solid #44346C;
    border-radius: 18px;
    padding: 22px;
    transition: all 0.3s ease;
    animation: fadeUp 0.7s ease both;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: #A78BFA;
    box-shadow: 0 10px 35px #8B5CF633;
}

[data-testid="stMetricLabel"] {
    color: #A5B4FC !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: 800;
}

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(110deg, #7C3AED, #2563EB);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.7rem 1.3rem;
    font-weight: 700;
    transition: all 0.25s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px #8B5CF655;
    color: white;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] > div {
    background: #171F35 !important;
    color: #F8FAFC !important;
    border: 1px solid #39466A !important;
    border-radius: 10px !important;
}

/* FORM */

[data-testid="stForm"] {
    background: linear-gradient(135deg, #151D35, #211A3D);
    border: 1px solid #413465;
    padding: 25px;
    border-radius: 20px;
}

/* CUSTOM CARDS */

.game-card {
    background: linear-gradient(145deg, #1B2340, #21183E);
    border: 1px solid #413465;
    border-radius: 18px;
    padding: 25px;
    margin: 12px 0;
    transition: all 0.3s ease;
}

.game-card:hover {
    transform: translateY(-4px);
    border-color: #8B5CF6;
    box-shadow: 0 10px 30px #8B5CF622;
}

.game-card h2 {
    color: #C4B5FD !important;
}

.feature {
    background: #8B5CF622;
    border: 1px solid #6750A4;
    color: #DDD6FE;
    padding: 10px 14px;
    border-radius: 10px;
    margin: 6px 0;
}

/* TABLE */

[data-testid="stDataFrame"] {
    border: 1px solid #343D5B;
    border-radius: 14px;
    overflow: hidden;
}

/* DIVIDER */

hr {
    border-color: #343052;
}

/* PROGRESS */

.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #8B5CF6, #22D3EE);
}

/* ANIMATIONS */

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes gradientMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HERO
# =====================================================

st.markdown("""
<div class="hero">
    <div class="tag">✦ NEXT-GENERATION AI CONTENT ENGINE</div>
    <h1>🎮 PlayForge AI</h1>
    <p>
        Imagine. Generate. Innovate.<br>
        Your personalized AI-powered game creation studio.
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown("# 🎮 PlayForge AI")
st.sidebar.caption("PERSONALIZED AI CONTENT ENGINE")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Generate Ideas",
        "Evaluate Content",
        "Prompt Comparison",
        "History",
        "User Feedback"
    ]
)

st.sidebar.divider()

if check_ollama():
    st.sidebar.success("● LLM Connected")
    st.sidebar.caption("Model: Llama 3.2 3B")
else:
    st.sidebar.error("● LLM Offline")
    st.sidebar.caption("Start Ollama to generate ideas.")

st.sidebar.markdown("---")
st.sidebar.caption("Built with Python • Ollama • Streamlit")


# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.subheader("YOUR AI WORKSPACE")
    st.title("Welcome to your creative studio ✨")

    st.write(
        "Generate intelligent game concepts, evaluate content "
        "quality and discover creative possibilities."
    )

    generations = get_generations()
    feedback = get_feedback()

    average_rating = (
        sum(row[1] for row in feedback) / len(feedback)
        if feedback else 0
    )

    average_latency = (
        sum(row[3] for row in generations) / len(generations)
        if generations else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Generations", len(generations), "AI Creations")
    col2.metric("Feedback Entries", len(feedback), "User Responses")
    col3.metric("Average Rating", f"{average_rating:.1f}/5", "User Satisfaction")
    col4.metric("Avg. Latency", f"{average_latency:.2f}s", "Response Time")

    st.divider()

    left, right = st.columns([1.5, 1])

    with left:

        st.subheader("🚀 Recent Generations")

        if generations:

            df = pd.DataFrame(
                generations,
                columns=[
                    "ID", "Title", "Interests",
                    "Latency", "Scores", "Created At"
                ]
            )

            st.dataframe(
                df[["ID", "Title", "Interests", "Latency"]],
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("Your creative journey starts here. Generate your first game!")

    with right:

        st.subheader("⚡ Quick Actions")

        if st.button("✨ Create New Game Idea", use_container_width=True):
            st.session_state["navigate_generator"] = True
            st.rerun()

        if st.button("📊 View Analytics", use_container_width=True):
            st.session_state["navigate_evaluation"] = True
            st.rerun()

        st.markdown("""
        <div class="game-card">
            <h3>💡 AI Studio</h3>
            <p>Turn imagination into intelligent gaming concepts.</p>
        </div>
        """, unsafe_allow_html=True)


# =====================================================
# GENERATE IDEAS
# =====================================================

elif page == "Generate Ideas":

    st.subheader("AI CONTENT GENERATION")
    st.title("✨ Create Your Next Game")

    st.write(
        "Tell our AI engine about your interests and let it "
        "design a personalized game concept."
    )

    with st.form("generator_form"):

        st.markdown("### 👤 User Interest Profile")

        interests = st.text_input(
            "What are you interested in?",
            placeholder="Space, adventure, puzzles, science..."
        )

        col1, col2 = st.columns(2)

        with col1:

            genre = st.selectbox(
                "Preferred Genre",
                [
                    "Adventure",
                    "Puzzle",
                    "Strategy",
                    "Action",
                    "Simulation",
                    "Fantasy",
                    "Educational",
                    "Mystery"
                ]
            )

            platform = st.selectbox(
                "Gaming Platform",
                ["Mobile", "PC", "Web", "Console"]
            )

        with col2:

            difficulty = st.selectbox(
                "Difficulty",
                ["Easy", "Medium", "Hard"]
            )

            audience = st.selectbox(
                "Target Audience",
                ["Children", "Teenagers", "Adults", "Everyone"]
            )

        submitted = st.form_submit_button(
            "🚀 Generate Game Concept",
            use_container_width=True
        )

    if submitted:

        if not interests.strip():

            st.warning("Please enter your interests.")

        elif not check_ollama():

            st.error("Ollama is not running or model is unavailable.")

        else:

            prompt = build_prompt(
                interests,
                genre,
                platform,
                difficulty,
                audience
            )

            try:

                with st.spinner("✨ AI is imagining your next big game..."):

                    result = generate_content(prompt)

                    content = result["content"]

                    scores = evaluate_content(content, interests)

                    generation_id = save_generation(
                        content.get("title", "Untitled"),
                        interests,
                        content,
                        result["latency"],
                        scores
                    )

                    st.session_state["latest_content"] = content
                    st.session_state["latest_scores"] = scores
                    st.session_state["latest_id"] = generation_id
                    st.session_state["latest_latency"] = result["latency"]

            except Exception as e:

                st.error(f"Generation failed: {e}")

    if "latest_content" in st.session_state:

        content = st.session_state["latest_content"]
        scores = st.session_state["latest_scores"]

        st.divider()

        st.success("Your game concept has been generated!")

        st.markdown(
            f"""
            <div class="game-card">
                <div class="tag">AI GENERATED CONCEPT</div>
                <h2>🎮 {content.get("title", "Untitled")}</h2>
                <p>{content.get("description", "")}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("🎯 Game Details")

            st.write("**Genre:**", content.get("genre", "N/A"))
            st.write("**Difficulty:**", content.get("difficulty", "N/A"))
            st.write("**Target Audience:**", content.get("target_audience", "N/A"))

            st.subheader("📖 Storyline")

            st.write(content.get("storyline", ""))

        with col2:

            st.subheader("🕹️ Gameplay Mechanics")

            st.write(content.get("gameplay", ""))

            st.subheader("⭐ Unique Features")

            for feature in content.get("unique_features", []):
                st.markdown(
                    f'<div class="feature">✦ {feature}</div>',
                    unsafe_allow_html=True
                )

        st.divider()

        st.subheader("📊 AI Quality Evaluation")

        cols = st.columns(5)

        for col, (name, score) in zip(cols, scores.items()):

            col.metric(name, f"{score}/100")

        st.caption(
            "Scores are heuristic estimates, not validated human judgments."
        )

        st.progress(scores["Overall"] / 100)

        st.caption(
            f"Generation latency: {st.session_state['latest_latency']} seconds"
        )

        st.download_button(
            "⬇️ Download Game Concept",
            data=json.dumps(content, indent=4),
            file_name="playforge_game_idea.json",
            mime="application/json"
        )


# =====================================================
# EVALUATE CONTENT
# =====================================================

elif page == "Evaluate Content":

    st.subheader("CONTENT INTELLIGENCE")
    st.title("📊 AI Evaluation Studio")

    generations = get_generations()

    if not generations:

        st.info("Generate your first game idea to view evaluation metrics.")

    else:

        selected = st.selectbox(
            "Choose a generated game",
            generations,
            format_func=lambda x: f"#{x[0]} — {x[1]}"
        )

        if selected:

            record = get_generation_by_id(selected[0])

            content = json.loads(record[2])
            scores = json.loads(record[4])

            st.markdown(
                f'<div class="game-card"><h2>🎮 {record[1]}</h2></div>',
                unsafe_allow_html=True
            )

            st.subheader("Quality Metrics")

            cols = st.columns(5)

            for col, (name, score) in zip(cols, scores.items()):
                col.metric(name, f"{score}/100")

            df = pd.DataFrame(
                list(scores.items()),
                columns=["Metric", "Score"]
            )

            fig = px.bar(
                df,
                x="Metric",
                y="Score",
                range_y=[0, 100],
                color="Score",
                color_continuous_scale=["#2563EB", "#8B5CF6", "#22D3EE"],
                template="plotly_dark",
                title="Content Quality Analysis"
            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(fig, use_container_width=True)

            st.subheader("Generated Content")
            st.json(content)


# =====================================================
# PROMPT COMPARISON
# =====================================================

elif page == "Prompt Comparison":

    st.subheader("LLM EXPERIMENTATION")
    st.title("⚖️ Prompt Engineering Lab")

    st.write(
        "Compare a simple baseline prompt with an optimized prompt "
        "using the same user preferences."
    )

    with st.form("experiment_form"):

        interests = st.text_input(
            "Interests",
            "Space exploration, puzzles, science"
        )

        col1, col2 = st.columns(2)

        with col1:

            genre = st.selectbox(
                "Genre",
                ["Adventure", "Puzzle", "Strategy", "Fantasy"]
            )

            platform = st.selectbox(
                "Platform",
                ["Mobile", "PC", "Web"]
            )

        with col2:

            difficulty = st.selectbox(
                "Difficulty",
                ["Easy", "Medium", "Hard"]
            )

            audience = st.selectbox(
                "Audience",
                ["Children", "Teenagers", "Adults", "Everyone"]
            )

        run_experiment = st.form_submit_button(
            "⚡ Run A/B Experiment",
            use_container_width=True
        )

    if run_experiment:

        if not interests.strip():

            st.warning("Enter your interests first.")

        elif not check_ollama():

            st.error("Ollama is unavailable.")

        else:

            baseline = build_baseline_prompt(
                interests, genre, platform, difficulty, audience
            )

            optimized = build_prompt(
                interests, genre, platform, difficulty, audience
            )

            try:

                with st.spinner("Running both LLM experiments..."):

                    base_result = generate_content(baseline)
                    opt_result = generate_content(optimized)

                base_scores = evaluate_content(
                    base_result["content"], interests
                )

                opt_scores = evaluate_content(
                    opt_result["content"], interests
                )

                st.subheader("Baseline Generation")
                st.write(base_result["content"].get("title"))
                with st.expander("View baseline content"):
                    st.json(base_result["content"])

                st.subheader("Optimized Generation")
                st.write(opt_result["content"].get("title"))
                with st.expander("View optimized content"):
                    st.json(opt_result["content"])

                comparison = pd.DataFrame({
                    "Metric": list(base_scores.keys()),
                    "Baseline": list(base_scores.values()),
                    "Optimized": list(opt_scores.values())
                })

                st.subheader("📈 Performance Comparison")

                st.dataframe(
                    comparison,
                    use_container_width=True,
                    hide_index=True
                )

                chart = comparison.melt(
                    id_vars="Metric",
                    var_name="Prompt",
                    value_name="Score"
                )

                fig = px.bar(
                    chart,
                    x="Metric",
                    y="Score",
                    color="Prompt",
                    barmode="group",
                    range_y=[0, 100],
                    template="plotly_dark",
                    color_discrete_sequence=["#8B5CF6", "#22D3EE"]
                )

                fig.update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)"
                )

                st.plotly_chart(fig, use_container_width=True)

                difference = (
                    opt_scores["Overall"] -
                    base_scores["Overall"]
                )

                st.metric(
                    "Optimized Score Difference",
                    f"{difference:+d} points"
                )

                c1, c2 = st.columns(2)

                c1.metric(
                    "Baseline Latency",
                    f"{base_result['latency']:.2f}s"
                )

                c2.metric(
                    "Optimized Latency",
                    f"{opt_result['latency']:.2f}s"
                )

                st.info(
                    "One experiment is not enough to establish improvement. "
                    "Repeat across multiple test cases."
                )

            except Exception as e:

                st.error(f"Experiment failed: {e}")


# =====================================================
# HISTORY
# =====================================================

elif page == "History":

    st.subheader("YOUR CREATIVE LIBRARY")
    st.title("📚 Generation History")

    generations = get_generations()

    if generations:

        df = pd.DataFrame(
            generations,
            columns=[
                "ID", "Title", "Interests",
                "Latency", "Scores", "Created At"
            ]
        )

        st.metric("Total Saved Ideas", len(df))

        st.dataframe(
            df.drop(columns=["Scores"]),
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇️ Export History CSV",
            df.drop(columns=["Scores"]).to_csv(index=False),
            file_name="playforge_history.csv",
            mime="text/csv"
        )

        st.subheader("Explore Saved Ideas")

        for row in generations[:10]:

            with st.expander(f"🎮 {row[1]} — Idea #{row[0]}"):

                record = get_generation_by_id(row[0])

                st.json(json.loads(record[2]))

    else:

        st.info("No game ideas saved yet.")


# =====================================================
# USER FEEDBACK
# =====================================================

elif page == "User Feedback":

    st.subheader("USER EXPERIENCE")
    st.title("⭐ Feedback & Insights")

    generations = get_generations()

    if not generations:

        st.info("Generate a game idea before submitting feedback.")

    else:

        options = {
            f"#{row[0]} — {row[1]}": row[0]
            for row in generations
        }

        with st.form("feedback_form"):

            selected = st.selectbox(
                "Select Game Concept",
                list(options.keys())
            )

            rating = st.slider(
                "How would you rate this AI-generated idea?",
                1, 5, 4
            )

            comments = st.text_area(
                "What should AI improve?",
                placeholder="Share your suggestions..."
            )

            submit = st.form_submit_button(
                "⭐ Submit Feedback",
                use_container_width=True
            )

        if submit:

            save_feedback(
                options[selected],
                rating,
                comments
            )

            st.success("Thank you! Your feedback has been saved.")

    st.divider()

    st.subheader("📊 Feedback Analytics")

    feedback = get_feedback()

    if feedback:

        df = pd.DataFrame(
            feedback,
            columns=[
                "Generation ID",
                "Rating",
                "Comments",
                "Created At"
            ]
        )

        c1, c2 = st.columns(2)

        c1.metric("Total Reviews", len(df))

        c2.metric(
            "Average Rating",
            f"{df['Rating'].mean():.2f}/5"
        )

        fig = px.histogram(
            df,
            x="Rating",
            nbins=5,
            title="User Satisfaction Distribution",
            color_discrete_sequence=["#8B5CF6"],
            template="plotly_dark"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("Feedback analytics will appear after users submit reviews.")


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<hr>
<div style="text-align:center; padding:20px; color:#8993B5;">
    <h4 style="color:#C4B5FD;">🎮 PLAYFORGE AI</h4>
    <p>Powered by Python • Ollama • Llama 3.2 • Streamlit</p>
    <p>Imagine. Generate. Innovate.</p>
</div>
""", unsafe_allow_html=True)
