import streamlit as st

from resume_parser import extract_resume_text
from text_processor import clean_text
from skill_extractor import extract_skills
from skill_gap import analyze_skill_gap


# ============================================================
# PAGE SETUP
# ============================================================

st.set_page_config(
    page_title="AI Resume–Job Matcher",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# CSS
# ============================================================

st.html("""
<style>

:root {
    --navy: #102f5f;
    --navy-dark: #082651;
    --blue: #315ff4;
    --purple: #5140c8;
    --green: #08ad79;
    --green-light: #effbf6;
    --orange: #d95622;
    --orange-light: #fff6f1;
    --text: #17345e;
    --muted: #6d7e96;
    --border: #dce5ef;
    --page: #f5f8fc;
}


/* ==========================================================
   STREAMLIT CLEANUP
   ========================================================== */

header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

.stApp {
    background: var(--page);
    color: var(--text);
}

.block-container {
    max-width: 1450px;
    padding-top: 0 !important;
    padding-bottom: 35px !important;
    padding-left: 24px !important;
    padding-right: 24px !important;
}


/* ==========================================================
   HERO
   ========================================================== */

.hero {
    position: relative;

    margin-left: -24px;
    margin-right: -24px;

    min-height: 315px;

    padding: 48px 55px 80px;

    overflow: hidden;

    color: white;

    background:
        radial-gradient(
            circle at 88% 20%,
            rgba(109, 84, 245, 0.65),
            transparent 32%
        ),
        linear-gradient(
            115deg,
            #082957 0%,
            #123f80 54%,
            #4c3bc4 100%
        );
}

.hero::after {
    content: "";

    position: absolute;

    left: -5%;
    bottom: -125px;

    width: 110%;
    height: 165px;

    background: var(--page);

    border-radius: 50%;
}

.hero-content {
    position: relative;

    z-index: 3;

    display: flex;

    justify-content: space-between;

    align-items: center;

    gap: 50px;

    max-width: 1340px;

    margin: auto;
}

.hero-left {
    flex: 1;

    max-width: 660px;
}

.hero-title {
    font-size: clamp(32px, 3.1vw, 47px);

    line-height: 1.08;

    letter-spacing: -1.7px;

    font-weight: 850;

    margin-bottom: 18px;
}

.hero-description {
    max-width: 620px;

    color: rgba(255,255,255,0.88);

    font-size: 15px;

    line-height: 1.65;
}


/* ==========================================================
   PROCESS
   ========================================================== */

.process {
    display: flex;

    align-items: center;

    justify-content: center;

    gap: 10px;

    min-width: 440px;
}

.process-item {
    width: 112px;

    text-align: center;
}

.process-circle {
    width: 60px;
    height: 60px;

    margin: 0 auto 9px;

    display: flex;

    align-items: center;
    justify-content: center;

    border-radius: 50%;

    background:
        linear-gradient(
            145deg,
            #4f91ff,
            #625be6
        );

    box-shadow:
        0 9px 24px rgba(0,0,0,0.2);

    font-size: 24px;
}

.process-title {
    font-size: 12px;

    font-weight: 800;

    white-space: nowrap;
}

.process-sub {
    margin-top: 5px;

    color: rgba(255,255,255,0.72);

    font-size: 10px;
}

.process-arrow {
    margin-top: -25px;

    font-size: 24px;

    opacity: 0.8;
}


/* ==========================================================
   SPACE
   ========================================================== */

.top-space {
    height: 4px;
}


/* ==========================================================
   GENERAL CARDS
   ========================================================== */

.card {
    background: white;

    border: 1px solid var(--border);

    border-radius: 15px;

    padding: 21px;

    box-shadow:
        0 6px 24px rgba(25, 55, 90, 0.065);
}

.card-heading {
    display: flex;

    align-items: center;

    gap: 11px;

    color: var(--text);

    font-size: 18px;

    font-weight: 800;
}

.card-icon {
    width: 40px;
    height: 40px;

    flex-shrink: 0;

    display: flex;

    align-items: center;
    justify-content: center;

    border-radius: 11px;

    background: #eef2ff;

    font-size: 19px;
}

.card-description {
    margin-left: 51px;

    margin-top: 4px;

    color: var(--muted);

    font-size: 12px;

    line-height: 1.55;
}


/* ==========================================================
   FILE UPLOADER
   ========================================================== */

[data-testid="stFileUploader"] {
    margin-top: 13px;

    padding: 5px;

    border: 2px dashed #afc5eb;

    border-radius: 13px;

    background: #f8faff;
}

[data-testid="stFileUploaderDropzone"] {
    min-height: 145px;

    border-radius: 9px;

    background: #f8faff;
}

[data-testid="stFileUploaderDropzoneInstructions"] {
    color: #29466e;
}

[data-testid="stFileUploaderDropzone"] button {
    border-radius: 8px !important;

    border: 1px solid #d5def0 !important;

    background: white !important;

    color: #315ff4 !important;

    font-weight: 700 !important;
}


/* ==========================================================
   UPLOADED FILE
   ========================================================== */

.file-ready {
    margin-top: 11px;

    display: flex;

    justify-content: space-between;

    align-items: center;

    padding: 11px 13px;

    border: 1px solid var(--border);

    border-radius: 10px;

    background: #fbfcff;

    color: #17375f;

    font-size: 12px;
}

.file-name {
    font-weight: 750;
}

.ready-text {
    color: #087b49;

    font-weight: 800;
}


/* ==========================================================
   JOB DESCRIPTION
   ========================================================== */

.job-card {
    margin-top: 17px;
}

.stTextArea {
    margin-top: 13px;
}

.stTextArea textarea {
    min-height: 225px !important;

    border: 1px solid #d4dfed !important;

    border-radius: 11px !important;

    background: #fbfcff !important;

    color: #243c60 !important;

    font-size: 13px !important;

    line-height: 1.55 !important;

    padding: 14px !important;
}

.stTextArea textarea:focus {
    border-color: #5571f3 !important;

    box-shadow:
        0 0 0 2px rgba(85,113,243,0.10) !important;
}


/* ==========================================================
   ANALYZE BUTTON
   ========================================================== */

.stButton {
    margin-top: 14px;
}

.stButton > button {
    width: 100%;

    min-height: 51px;

    border: 0 !important;

    border-radius: 11px !important;

    color: white !important;

    background:
        linear-gradient(
            100deg,
            #5b38ef,
            #2f70f3
        ) !important;

    font-size: 14px !important;

    font-weight: 800 !important;

    box-shadow:
        0 7px 18px rgba(75,79,220,0.24);

    transition: all 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-1px);

    box-shadow:
        0 10px 24px rgba(75,79,220,0.31);
}


/* ==========================================================
   RESULTS CARD
   ========================================================== */

.result-card {
    background: white;

    border: 1px solid var(--border);

    border-radius: 15px;

    padding: 22px;

    box-shadow:
        0 6px 24px rgba(25,55,90,0.065);
}

.badge {
    display: inline-flex;

    align-items: center;

    padding: 7px 12px;

    border-radius: 20px;

    border: 1px solid #bce8d2;

    background: #effbf5;

    color: #087b49;

    font-size: 11px;

    font-weight: 800;
}


/* ==========================================================
   SCORE
   ========================================================== */

.score-section {
    display: flex;

    align-items: center;

    gap: 30px;

    padding-top: 18px;
}

.score-circle {
    width: 190px;
    height: 190px;

    flex-shrink: 0;

    position: relative;

    display: flex;

    align-items: center;
    justify-content: center;

    border-radius: 50%;

    background:
        conic-gradient(
            #09b77d calc(var(--score) * 1%),
            #dce4ed 0
        );
}

.score-circle::before {
    content: "";

    position: absolute;

    width: 148px;
    height: 148px;

    border-radius: 50%;

    background: white;
}

.score-content {
    position: relative;

    z-index: 2;

    text-align: center;
}

.score-value {
    color: #112e56;

    font-size: 39px;

    line-height: 1;

    font-weight: 850;
}

.score-caption {
    margin-top: 7px;

    color: #74849a;

    font-size: 12px;

    font-weight: 650;
}

.score-info {
    flex: 1;
}

.score-title {
    margin-bottom: 8px;

    color: #132f57;

    font-size: 27px;

    line-height: 1.15;

    font-weight: 850;
}

.score-description {
    max-width: 460px;

    color: #65778f;

    font-size: 13px;

    line-height: 1.65;
}


/* ==========================================================
   STATS
   ========================================================== */

.stats {
    margin-top: 16px;
}

.stat-card {
    min-height: 93px;

    padding: 15px;

    border-radius: 11px;

    border: 1px solid var(--border);

    background: #f8faff;
}

.stat-card.green {
    background: #f1fcf8;

    border-color: #c9ecdf;
}

.stat-card.orange {
    background: #fff8f3;

    border-color: #f2d5c2;
}

.stat-value {
    color: #112e56;

    font-size: 27px;

    font-weight: 850;
}

.stat-value.orange {
    color: #c3481d;
}

.stat-label {
    margin-top: 4px;

    color: #687a91;

    font-size: 11px;

    line-height: 1.35;
}


/* ==========================================================
   SKILLS
   ========================================================== */

.skill-area {
    margin-top: 16px;
}

.skill-box {
    min-height: 170px;

    padding: 16px;

    border-radius: 11px;

    border: 1px solid var(--border);
}

.skill-box.green {
    background: #f2fcf8;

    border-color: #c7eadc;
}

.skill-box.orange {
    background: #fff8f4;

    border-color: #f0d4c6;
}

.skill-title {
    display: flex;

    justify-content: space-between;

    align-items: center;

    color: #087b49;

    font-size: 14px;

    font-weight: 850;
}

.skill-title.orange {
    color: #bf4318;
}

.skill-count {
    font-size: 11px;
}

.skill-description {
    margin-top: 8px;

    color: #6a7b91;

    font-size: 11px;

    line-height: 1.45;
}

.tags {
    display: flex;

    flex-wrap: wrap;

    gap: 7px;

    margin-top: 13px;
}

.tag {
    padding: 6px 10px;

    border-radius: 16px;

    font-size: 10px;

    font-weight: 750;
}

.tag.green {
    background: #d8f4e8;

    color: #087b49;
}

.tag.orange {
    background: #ffe5d8;

    color: #b84014;
}


/* ==========================================================
   COVERAGE
   ========================================================== */

.coverage {
    margin-top: 13px;

    padding: 15px;

    border-radius: 11px;

    border: 1px solid var(--border);

    background: white;
}

.coverage-head {
    display: flex;

    justify-content: space-between;

    color: #1a3459;

    font-size: 13px;

    font-weight: 800;
}

.coverage-track {
    width: 100%;

    height: 10px;

    margin-top: 10px;

    overflow: hidden;

    border-radius: 20px;

    background: #e1e7ee;
}

.coverage-fill {
    height: 100%;

    border-radius: 20px;

    background:
        linear-gradient(
            90deg,
            #13b986,
            #08a985
        );
}

.coverage-text {
    margin-top: 7px;

    color: #6b7c92;

    font-size: 11px;
}


/* ==========================================================
   DETAILS
   ========================================================== */

[data-testid="stExpander"] {
    margin-top: 9px;

    border: 1px solid var(--border) !important;

    border-radius: 10px !important;

    background: white !important;
}

[data-testid="stExpander"] summary {
    color: #203c63 !important;

    font-weight: 700 !important;
}


/* ==========================================================
   EMPTY RESULT
   ========================================================== */

.empty-result {
    min-height: 490px;

    display: flex;

    align-items: center;

    justify-content: center;

    text-align: center;
}

.empty-icon {
    width: 74px;
    height: 74px;

    margin: auto auto 16px;

    display: flex;

    align-items: center;
    justify-content: center;

    border-radius: 20px;

    background: #eef2ff;

    font-size: 35px;
}

.empty-title {
    color: #15345f;

    font-size: 25px;

    font-weight: 850;
}

.empty-text {
    max-width: 410px;

    margin: 10px auto 0;

    color: #718197;

    font-size: 13px;

    line-height: 1.6;
}


/* ==========================================================
   ERROR
   ========================================================== */

[data-testid="stAlert"] {
    border-radius: 10px;
}


/* ==========================================================
   RESPONSIVE
   ========================================================== */

@media (max-width: 1100px) {

    .hero {
        padding-left: 35px;
        padding-right: 35px;
    }

    .hero-content {
        gap: 25px;
    }

    .process {
        min-width: 390px;
    }

    .process-item {
        width: 90px;
    }

    .score-section {
        gap: 20px;
    }

    .score-circle {
        width: 165px;
        height: 165px;
    }

    .score-circle::before {
        width: 129px;
        height: 129px;
    }
}


@media (max-width: 850px) {

    .hero {
        min-height: auto;

        padding-bottom: 90px;
    }

    .hero-content {
        flex-direction: column;

        align-items: flex-start;
    }

    .process {
        width: 100%;

        justify-content: flex-start;
    }

    .score-section {
        flex-direction: column;

        text-align: center;
    }

    .score-description {
        margin: auto;
    }
}

</style>
""")


# ============================================================
# HERO
# ============================================================

st.html("""
<div class="hero">

    <div class="hero-content">

        <div class="hero-left">

            <div class="hero-title">
                AI Resume–Job Matcher<br>
                & Skill Gap Analyzer
            </div>

            <div class="hero-description">
                Upload your resume and paste a job description
                to get a personalized match score, identify your
                strengths, and discover the skills you can improve.
            </div>

        </div>


        <div class="process">

            <div class="process-item">

                <div class="process-circle">
                    ☁
                </div>

                <div class="process-title">
                    1. Upload Resume
                </div>

                <div class="process-sub">
                    PDF or DOCX
                </div>

            </div>


            <div class="process-arrow">
                →
            </div>


            <div class="process-item">

                <div class="process-circle">
                    ▤
                </div>

                <div class="process-title">
                    2. Add Job
                </div>

                <div class="process-sub">
                    Paste description
                </div>

            </div>


            <div class="process-arrow">
                →
            </div>


            <div class="process-item">

                <div class="process-circle">
                    ▥
                </div>

                <div class="process-title">
                    3. Get Results
                </div>

                <div class="process-sub">
                    Match & skill gaps
                </div>

            </div>

        </div>

    </div>

</div>
""")


# ============================================================
# MAIN LAYOUT
# ============================================================

st.write("")


left, right = st.columns(
    [0.44, 0.56],
    gap="large"
)


# ============================================================
# LEFT SIDE
# ============================================================

with left:

    # --------------------------------------------------------
    # RESUME
    # --------------------------------------------------------

    st.html("""
    <div class="card">

        <div class="card-heading">

            <div class="card-icon">
                📄
            </div>

            Upload Your Resume

        </div>

        <div class="card-description">
            Drag and drop your PDF or DOCX file,
            or click to browse.
        </div>

    </div>
    """)


    uploaded_resume = st.file_uploader(
        "Resume file",
        type=["pdf", "docx"],
        label_visibility="collapsed"
    )


    if uploaded_resume:

        safe_name = (
            uploaded_resume.name
            .replace("<", "")
            .replace(">", "")
        )

        st.html(f"""
        <div class="file-ready">

            <span class="file-name">
                📄 {safe_name}
            </span>

            <span class="ready-text">
                ✓ Ready
            </span>

        </div>
        """)


    # --------------------------------------------------------
    # JOB DESCRIPTION
    # --------------------------------------------------------

    st.html("""
    <div class="card job-card">

        <div class="card-heading">

            <div class="card-icon">
                💼
            </div>

            Job Description

        </div>

        <div class="card-description">
            Paste the complete job description you're
            applying for.
        </div>

    </div>
    """)


    job_description = st.text_area(
        "Job description",
        height=230,
        placeholder=(
            "Example:\n\n"
            "We are looking for an AI/ML Intern with strong "
            "Python, SQL, machine learning and data analysis "
            "skills..."
        ),
        label_visibility="collapsed"
    )


    analyze = st.button(
        "✨  Analyze Resume  →"
    )


# ============================================================
# RIGHT SIDE
# ============================================================

with right:

    # ========================================================
    # BEFORE ANALYSIS
    # ========================================================

    if not analyze:

        st.html("""
        <div class="result-card">

            <span class="badge">
                ● Ready to Analyze
            </span>

            <div class="empty-result">

                <div>

                    <div class="empty-icon">
                        📊
                    </div>

                    <div class="empty-title">
                        Your Match Results
                    </div>

                    <div class="empty-text">
                        Upload your resume and paste a job
                        description. Your similarity score,
                        matched skills and skill gaps will
                        appear here.
                    </div>

                </div>

            </div>

        </div>
        """)


    # ========================================================
    # VALIDATION
    # ========================================================

    elif uploaded_resume is None:

        st.error(
            "Please upload your resume first."
        )


    elif not job_description.strip():

        st.error(
            "Please paste the job description first."
        )


    # ========================================================
    # ANALYSIS
    # ========================================================

    else:

        try:

            with st.spinner(
                "Analyzing resume and job requirements..."
            ):

                # --------------------------------------------
                # RESUME TEXT
                # --------------------------------------------

                resume_text = extract_resume_text(
                    uploaded_resume
                )

                if not resume_text:

                    st.error(
                        "No readable text was found "
                        "in the uploaded resume."
                    )

                    st.stop()


                # --------------------------------------------
                # CLEAN TEXT
                # --------------------------------------------

                resume_clean = clean_text(
                    resume_text
                )

                job_clean = clean_text(
                    job_description
                )


                # --------------------------------------------
                # SKILLS
                # --------------------------------------------

                resume_skills = extract_skills(
                    resume_clean
                )

                job_skills = extract_skills(
                    job_clean
                )


                # --------------------------------------------
                # GAP ANALYSIS
                # --------------------------------------------

                analysis = analyze_skill_gap(
                    resume_skills,
                    job_skills
                )


            # =================================================
            # GET RESULTS
            # =================================================

            matched = analysis.get(
                "matched_skills",
                []
            )

            missing = analysis.get(
                "missing_skills",
                []
            )


            # =================================================
            # ACTUAL SIMILARITY SCORE
            #
            # matched / (matched + missing)
            #
            # Example:
            #
            # 5 matched
            # 3 missing
            #
            # 5 / 8 = 62.5%
            #
            # Result = 62%
            # =================================================

            total_job_skills = (
                len(matched)
                + len(missing)
            )


            if total_job_skills > 0:

                score = round(
                    len(matched)
                    / total_job_skills
                    * 100
                )

            else:

                score = 0


            score = max(
                0,
                min(100, score)
            )


            # =================================================
            # RESULT MESSAGE
            # =================================================

            if score >= 80:

                title = "Excellent Match!"

                description = (
                    "Your resume aligns very well with "
                    "the skills detected in this role."
                )

            elif score >= 60:

                title = "Good Match!"

                description = (
                    "Your resume has a solid overlap with "
                    "this role, with a few skills to improve."
                )

            elif score >= 40:

                title = "Potential Match"

                description = (
                    "You have some relevant skills, but "
                    "there are important areas to strengthen."
                )

            else:

                title = "Needs Improvement"

                description = (
                    "Your current resume has limited overlap "
                    "with this job. Focus on the missing skills."
                )


            # =================================================
            # SCORE CARD
            # =================================================

            st.html(f"""
            <div class="result-card">

                <span class="badge">
                    ✓ Analysis Complete
                </span>


                <div class="score-section">

                    <div
                        class="score-circle"
                        style="--score:{score};"
                    >

                        <div class="score-content">

                            <div class="score-value">
                                {score}%
                            </div>

                            <div class="score-caption">
                                Match Score
                            </div>

                        </div>

                    </div>


                    <div class="score-info">

                        <div class="score-title">
                            {title}
                        </div>

                        <div class="score-description">
                            {description}
                        </div>

                    </div>

                </div>

            </div>
            """)


            # =================================================
            # STAT CARDS
            # =================================================

            st.write("")

            stat1, stat2, stat3 = st.columns(3)


            with stat1:

                st.html(f"""
                <div class="stat-card">

                    <div class="stat-value">
                        {len(resume_skills)}
                    </div>

                    <div class="stat-label">
                        Skills Detected<br>
                        in Your Resume
                    </div>

                </div>
                """)


            with stat2:

                st.html(f"""
                <div class="stat-card green">

                    <div class="stat-value">
                        {len(matched)}
                    </div>

                    <div class="stat-label">
                        Skills Matched<br>
                        with the Job
                    </div>

                </div>
                """)


            with stat3:

                st.html(f"""
                <div class="stat-card orange">

                    <div class="stat-value orange">
                        {len(missing)}
                    </div>

                    <div class="stat-label">
                        Skills Missing<br>
                        Topics to Learn
                    </div>

                </div>
                """)


            # =================================================
            # SKILL CARDS
            # =================================================

            skill1, skill2 = st.columns(2)


            # -------------------------------------------------
            # MATCHED
            # -------------------------------------------------

            with skill1:

                tags = ""

                for skill in matched:

                    tags += (
                        '<span class="tag green">'
                        f'{skill}'
                        '</span>'
                    )


                if not tags:

                    tags = (
                        '<span style="color:#718197;'
                        'font-size:11px;">'
                        'No matching skills detected.'
                        '</span>'
                    )


                st.html(f"""
                <div class="skill-box green">

                    <div class="skill-title">

                        <span>
                            ✓ Matched Skills
                        </span>

                        <span class="skill-count">
                            {len(matched)} found
                        </span>

                    </div>


                    <div class="skill-description">
                        Skills found in both your resume
                        and the job description.
                    </div>


                    <div class="tags">
                        {tags}
                    </div>

                </div>
                """)


            # -------------------------------------------------
            # MISSING
            # -------------------------------------------------

            with skill2:

                tags = ""

                for skill in missing:

                    tags += (
                        '<span class="tag orange">'
                        f'{skill}'
                        '</span>'
                    )


                if not tags:

                    tags = (
                        '<span style="color:#718197;'
                        'font-size:11px;">'
                        'No skill gaps detected.'
                        '</span>'
                    )


                st.html(f"""
                <div class="skill-box orange">

                    <div class="skill-title orange">

                        <span>
                            ⚠ Missing Skills
                        </span>

                        <span class="skill-count">
                            {len(missing)} missing
                        </span>

                    </div>


                    <div class="skill-description">
                        Skills mentioned in the job but
                        not detected in your resume.
                    </div>


                    <div class="tags">
                        {tags}
                    </div>

                </div>
                """)


            # =================================================
            # COVERAGE
            # =================================================

            st.html(f"""
            <div class="coverage">

                <div class="coverage-head">

                    <span>
                        Skill Coverage
                    </span>

                    <span>
                        {score}%
                    </span>

                </div>


                <div class="coverage-track">

                    <div
                        class="coverage-fill"
                        style="width:{score}%"
                    ></div>

                </div>


                <div class="coverage-text">
                    Your resume covers {score}% of the
                    relevant skills detected from the job.
                </div>

            </div>
            """)


            # =================================================
            # DETAILED SKILLS
            # =================================================

            with st.expander(
                "👤  View all detected resume skills"
            ):

                if resume_skills:

                    st.write(
                        ", ".join(
                            resume_skills
                        )
                    )

                else:

                    st.write(
                        "No recognized skills detected."
                    )


            with st.expander(
                "💼  View all detected job skills"
            ):

                if job_skills:

                    st.write(
                        ", ".join(
                            job_skills
                        )
                    )

                else:

                    st.write(
                        "No recognized skills detected."
                    )


        except Exception as error:

            st.error(
                f"Analysis failed: {error}"
            )


#.\venv\Scripts\Activate.ps1
#python -m streamlit run app.py