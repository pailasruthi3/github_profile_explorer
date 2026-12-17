import streamlit as st
import github_api
import html

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="GitHub Profile Explorer",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --lavender-bg: #EDE7F6;
    --card-bg: #FAF8FF;
    --purple: #6A3FA0;
    --dark-purple: #43246B;
    --light-purple: #DCCCF2;
    --text-purple: #392052;
    --muted-purple: #78658D;
}

.stApp {
    background-color: var(--lavender-bg);
    font-family: 'Inter', sans-serif;
    color: var(--text-purple);
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* Main heading */

.hero {
    background: linear-gradient(120deg, #4B286F, #7650A8);
    padding: 45px 48px;
    border-radius: 22px;
    margin-bottom: 35px;
    box-shadow: 0 12px 30px rgba(67, 36, 107, 0.18);
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 12px;
}

.hero p {
    color: #E9DDF7 !important;
    font-size: 16px;
    margin-bottom: 0;
}

/* Section headings */

.section-heading {
    color: var(--dark-purple);
    font-size: 23px;
    font-weight: 750;
    margin: 28px 0 18px 0;
}

/* Input labels */

.stTextInput label {
    color: var(--dark-purple) !important;
    font-weight: 600 !important;
    font-size: 15px !important;
}

/* Input box */

.stTextInput input {
    background-color: #FFFFFF !important;
    color: #43246B !important;
    border: 1.5px solid #B99BD9 !important;
    border-radius: 10px !important;
    padding: 13px !important;
    font-size: 15px !important;
}

.stTextInput input::placeholder {
    color: #907DA5 !important;
    opacity: 1 !important;
}

.stTextInput input:focus {
    border-color: #6A3FA0 !important;
    box-shadow: 0 0 0 3px rgba(106, 63, 160, 0.13) !important;
}

/* Buttons */

.stButton button,
.stFormSubmitButton button {
    background: #6A3FA0 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 11px 25px !important;
    font-weight: 650 !important;
    transition: 0.2s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #43246B !important;
    box-shadow: 0 5px 15px rgba(67, 36, 107, 0.2);
}

/* Profile card */

.profile-card {
    background: #FAF8FF;
    border: 1px solid #D8C6ED;
    border-radius: 18px;
    padding: 27px;
    margin: 15px 0 25px 0;
    box-shadow: 0 7px 22px rgba(67, 36, 107, 0.07);
}

.profile-name {
    color: #43246B;
    font-size: 25px;
    font-weight: 750;
    margin-bottom: 5px;
}

.profile-login {
    color: #80699B;
    font-size: 14px;
}

.profile-bio {
    color: #59446F;
    font-size: 15px;
    margin-top: 16px;
    line-height: 1.6;
}

/* Metric cards */

.metric-card {
    background: #FAF8FF;
    border: 1px solid #D8C6ED;
    border-radius: 14px;
    padding: 20px 12px;
    text-align: center;
    box-shadow: 0 5px 15px rgba(67, 36, 107, 0.06);
    margin-bottom: 15px;
}

.metric-value {
    color: #5C3290;
    font-size: 27px;
    font-weight: 800;
}

.metric-label {
    color: #80699B;
    font-size: 13px;
    font-weight: 600;
    margin-top: 5px;
}

/* Repository cards */

.repo-card {
    background: #FAF8FF;
    border: 1px solid #D8C6ED;
    border-left: 4px solid #7650A8;
    border-radius: 13px;
    padding: 20px;
    margin-bottom: 16px;
    box-shadow: 0 5px 15px rgba(67, 36, 107, 0.05);
    transition: 0.2s ease;
}

.repo-card:hover {
    border-left-color: #43246B;
    box-shadow: 0 8px 20px rgba(67, 36, 107, 0.12);
    transform: translateY(-2px);
}

.repo-title {
    color: #563080;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 8px;
}

.repo-description {
    color: #705D83;
    font-size: 14px;
    line-height: 1.5;
    margin-bottom: 13px;
}

.repo-stats {
    color: #7650A8;
    font-size: 13px;
    font-weight: 600;
}

.repo-link {
    color: #6A3FA0 !important;
    font-size: 13px;
    font-weight: 650;
    text-decoration: none;
}

.repo-link:hover {
    color: #43246B !important;
    text-decoration: underline;
}

/* Footer */

.footer {
    text-align: center;
    color: #80699B;
    font-size: 13px;
    border-top: 1px solid #D8C6ED;
    padding-top: 22px;
    margin-top: 45px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>GitHub Profile Explorer</h1>
    <p>
        Discover developers, explore repositories and
        understand GitHub profiles in one place.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- SEARCH SECTION ----------------

st.markdown(
    '<div class="section-heading">Explore GitHub Profiles</div>',
    unsafe_allow_html=True
)

with st.form("github_search_form"):
    username = st.text_input(
        "GitHub Username",
        placeholder="Enter a GitHub username (e.g. octocat)"
    )

    search_button = st.form_submit_button(
        "Search Profile",
        use_container_width=False
    )


# ---------------- FETCH AND DISPLAY DATA ----------------

if search_button:

    username = username.strip()

    if not username:
        st.warning("Please enter a GitHub username.")

    else:

        with st.spinner("Fetching GitHub profile..."):

            profile = github_api.get_profile(username)

        if not isinstance(profile, dict):

            st.error(str(profile))

        else:

            st.success("GitHub profile retrieved successfully.")

            # Profile information

            name = profile.get("name") or username
            bio = profile.get("bio") or "No bio available."
            location = profile.get("location") or "Not specified"
            avatar = profile.get("avatar_url")
            profile_url = profile.get("html_url")

            safe_name = html.escape(str(name))
            safe_username = html.escape(str(username))
            safe_bio = html.escape(str(bio))
            safe_location = html.escape(str(location))

            st.markdown(
                '<div class="section-heading">Developer Profile</div>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns([1, 4])

            with col1:
                if avatar:
                    st.image(avatar, width=135)

            with col2:

                st.markdown(
                    f"""
                    <div class="profile-card">
                        <div class="profile-name">{safe_name}</div>
                        <div class="profile-login">@{safe_username}</div>
                        <div class="profile-bio">{safe_bio}</div>
                        <p style="color:#705D83; font-size:14px;">
                            Location: {safe_location}
                        </p>
                        <a class="repo-link"
                           href="{html.escape(str(profile_url or '#'), quote=True)}"
                           target="_blank">
                           View GitHub Profile
                        </a>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            # Profile statistics

            st.markdown(
                '<div class="section-heading">Profile Statistics</div>',
                unsafe_allow_html=True
            )

            metrics = [
                ("Followers", profile.get("followers", 0)),
                ("Following", profile.get("following", 0)),
                ("Repositories", profile.get("public_repos", 0))
            ]

            columns = st.columns(3)

            for column, (label, value) in zip(columns, metrics):

                with column:
                    st.markdown(
                        f"""
                        <div class="metric-card">
                            <div class="metric-value">{value}</div>
                            <div class="metric-label">{label}</div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            # Repository information

            st.markdown(
                '<div class="section-heading">Public Repositories</div>',
                unsafe_allow_html=True
            )

            with st.spinner("Fetching repositories..."):
                repos = github_api.get_repositories(username)

            if not isinstance(repos, list):

                st.error(str(repos))

            elif not repos:

                st.info("No public repositories found.")

            else:

                st.caption(f"Showing {len(repos)} repositories")

                for repo in repos:

                    repo_name = html.escape(
                        str(repo.get("name") or "Unnamed repository")
                    )

                    description = html.escape(
                        str(repo.get("description") or
                            "No description available.")
                    )

                    stars = repo.get("stargazers_count", 0)
                    forks = repo.get("forks_count", 0)

                    repo_url = html.escape(
                        str(repo.get("html_url") or "#"),
                        quote=True
                    )

                    st.markdown(
                        f"""
                        <div class="repo-card">
                            <div class="repo-title">{repo_name}</div>
                            <div class="repo-description">
                                {description}
                            </div>
                            <div class="repo-stats">
                                Stars: {stars}
                                &nbsp;&nbsp; | &nbsp;&nbsp;
                                Forks: {forks}
                            </div>
                            <br>
                            <a class="repo-link"
                               href="{repo_url}"
                               target="_blank">
                               View Repository →
                            </a>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    GitHub Profile Explorer | Built with Python, Streamlit and GitHub REST API
</div>
""", unsafe_allow_html=True)