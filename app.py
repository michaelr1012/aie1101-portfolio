"""
Michael's personal portfolio
============================

A complete, beginner-friendly Streamlit portfolio app with an English /
Chinese switch and a polished visual design.

Run it from this folder with:

    streamlit run app.py

The script has seven short sections:

    1. Page setup    - the browser tab and the page width.
    2. Data          - the projects, stored in a list of dictionaries.
    3. Language      - the English and Chinese labels, plus session state.
    4. Look and feel - the CSS for the hero title, avatar and cards.
    5. Sidebar       - my photo, introduction, tech stack and language button.
    6. Main page     - two tabs: "About Me" and "My Projects".
    7. Contact       - a small contact banner plus the footer.

Project screenshots live in the "images/" folder. The app checks whether each
file exists, so the page still works before the images are added.
"""

import os

import streamlit as st

# ---------------------------------------------------------------------------
# 1. PAGE SETUP
# ---------------------------------------------------------------------------
# set_page_config must be the first Streamlit command in the script.
# layout="wide" gives the grid of project cards more room.
st.set_page_config(
    page_title="Michael · Portfolio",
    page_icon="🧑‍💻",
    layout="wide",
)

# ---------------------------------------------------------------------------
# 2. DATA
# ---------------------------------------------------------------------------
# Everything on the page comes from plain Python data. Adding a new project
# later only means adding one dictionary to PROJECTS; the layout code below
# does not need to change.

# A list of dictionaries: one dictionary per project.
# The required keys are: title, category, description and image_path.
# The extra keys (icon, tools, learned, next_step, highlight) only make the
# cards and the detail view richer.
# Every visible text also has a Chinese version with a "_zh" suffix
# (title_zh, description_zh, ...). The helper localized() picks the right one.
PROJECTS = [
    {
        "title": "AI Character",
        "title_zh": "AI 角色",
        "category": "AI",
        "description": (
            "A chatbot that role-plays a character I designed. "
            "Each message is sent to the DeepSeek API and the answer streams "
            "back into the chat. The API key lives in a .env file, so it is "
            "never written inside the code."
        ),
        "description_zh": (
            "一个会扮演我设计角色的聊天机器人。每条消息都会发送到 "
            "DeepSeek API，回复以流式方式显示在聊天窗口里。API 密钥保存在 "
            ".env 文件中，永远不会出现在代码里。"
        ),
        "image_path": "images/ai_char.png",
        "icon": "🤖",
        "tools": "Python · Streamlit · DeepSeek API · python-dotenv",
        "tools_zh": "Python · Streamlit · DeepSeek API · python-dotenv",
        "learned": (
            "How an HTTP API works, how to stream a reply into the page, and "
            "why secrets belong in environment variables instead of code."
        ),
        "learned_zh": (
            "HTTP API 如何工作、如何把回复流式显示在页面上，以及为什么密钥"
            "应该放在环境变量里而不是代码里。"
        ),
        "next_step": "Let the visitor pick a character from a dropdown.",
        "next_step_zh": "让访问者从下拉框里选择角色。",
        "highlight": (
            "The first time the bot answered fully in character, I understood "
            "why people call this vibe coding: the idea and the demo are one "
            "evening apart."
        ),
        "highlight_zh": (
            "第一次看到机器人完全用角色口吻回答时，我明白了大家为什么叫它 "
            "vibe coding：想法和演示之间只差一个晚上。"
        ),
    },
    {
        "title": "Virtual Dog Park",
        "title_zh": "虚拟狗狗公园",
        "category": "Web",
        "description": (
            "A web-based virtual pet built with HTML, CSS and JavaScript. The "
            "dog's name and stats are saved in the browser's local storage, "
            "so the park is still there after a page refresh."
        ),
        "description_zh": (
            "用 HTML、CSS 和 JavaScript 做的网页版虚拟宠物。狗狗的名字和状态"
            "保存在浏览器的本地存储里，所以刷新页面后公园依然还在。"
        ),
        "image_path": "images/dog_park.png",
        "icon": "🐶",
        "tools": "HTML · CSS · JavaScript · localStorage",
        "tools_zh": "HTML · CSS · JavaScript · 本地存储",
        "learned": (
            "How to update the page from JavaScript, and how localStorage "
            "keeps data without a server or a database."
        ),
        "learned_zh": (
            "如何用 JavaScript 更新页面，以及如何用本地存储在没有服务器、"
            "没有数据库的情况下保存数据。"
        ),
        "next_step": "Add a second pet and a small shop for treats.",
        "next_step_zh": "再加一只宠物，以及一个卖零食的小商店。",
        "highlight": (
            "Saving the pet in localStorage makes the park feel real: closing "
            "the tab no longer resets the game."
        ),
        "highlight_zh": (
            "把宠物存进本地存储之后，公园一下子变得真实了：关掉标签页也不会"
            "重置游戏。"
        ),
    },
    {
        "title": "Lunar Lander RL",
        "title_zh": "月球着陆器 RL",
        "category": "RL",
        "description": (
            "A reinforcement learning agent that learns to land a spaceship in "
            "Gymnasium's LunarLander environment. I trained it with PPO and "
            "compared the result with DQN."
        ),
        "description_zh": (
            "一个强化学习智能体，在 Gymnasium 的 LunarLander 环境里学习让"
            "飞船着陆。我用 PPO 训练它，并把结果和 DQN 做了对比。"
        ),
        "image_path": "images/lunar_lander.png",
        "icon": "🚀",
        "tools": "Python · Gymnasium · Stable-Baselines3 · PPO · DQN",
        "tools_zh": "Python · Gymnasium · Stable-Baselines3 · PPO · DQN",
        "learned": (
            "The difference between on-policy and off-policy learning, how "
            "rewards shape behaviour, and how to read a learning curve."
        ),
        "learned_zh": (
            "同策略学习和异策略学习的区别、奖励如何塑造行为，以及如何看懂"
            "学习曲线。"
        ),
        "next_step": "Train longer and test whether a tuned DQN can beat PPO.",
        "next_step_zh": "训练更久，看看调好参数的 DQN 能不能超过 PPO。",
        "highlight": (
            "Watching the average reward climb from negative to positive was "
            "the best graph I have ever made."
        ),
        "highlight_zh": (
            "看着平均奖励从负数一路涨到正数，那是我画过最棒的一张图。"
        ),
    },
]

# Contact details shown at the bottom of the page.
# My contact details, shown at the bottom of the page.
CONTACT_EMAIL = "126091058@link.cuhk.edu.cn"
GITHUB_URL = "https://github.com/michaelr1012"
GITHUB_LABEL = "github.com/michaelr1012"
AVATAR_PATH = "images/avatar.jpg"

# The competition project that gets its own tab.
COMPETITION_URL = "https://todays-reckoning-time-management.streamlit.app/"
COMPETITION_README_URL = (
    "https://github.com/michaelr1012/todays-reckoning/blob/main/README.md"
)
COMPETITION_LOG_URL = (
    "https://github.com/michaelr1012/todays-reckoning/blob/main/"
    "docs/ai_collaboration_log.md"
)
COMPETITION_IMAGE = "images/todays_reckoning.png"
COMPETITION_ACCESS_CODE = "raccoon2026"
COMPETITION_VIDEO_URL = (
    "https://1drv.ms/v/c/BB72C67555E9514D/"
    "IQDzPPeTAmA2QK26WXJ5jGGbAU0NikAj0eexTrnapP7G8xc"
)

# Build the list of filter options from the data above.
# It starts with "All" and then adds each category only once.
# These codes are internal and stay the same in both languages, so the
# filter never loses its choice when the language changes.
CATEGORY_OPTIONS = ["All"]
for project in PROJECTS:
    if project["category"] not in CATEGORY_OPTIONS:
        CATEGORY_OPTIONS.append(project["category"])

# ---------------------------------------------------------------------------
# 3. LANGUAGE
# ---------------------------------------------------------------------------
# Every label on the page lives in this dictionary, once in English ("en")
# and once in Chinese ("zh"). The visitor's choice is saved in session state,
# so it survives every rerun.
st.session_state.setdefault("language", "en")
# "selected_project" holds the title of the project whose full story is open.
st.session_state.setdefault("selected_project", None)
# One-shot flag: after a card button is clicked, scroll to the full story.
st.session_state.setdefault("scroll_to_detail", False)
# A new key per click forces the scroll script to mount and run again.
st.session_state.setdefault("scroll_serial", 0)

lang = st.session_state["language"]

TEXT = {
    "en": {
        "language_button": "中文",
        "sidebar_caption": "First-year student · Vibe Coder",
        "sidebar_intro": (
            "Hi, I'm **Michael**. I'm a first-year university student who is "
            "passionate about **Vibe Coding** and **AI**. I like turning small "
            "ideas into working apps, and I learn fastest when I build "
            "something real."
        ),
        "tech_stack_header": "Tech stack",
        "sidebar_footer": "Built with Python and Streamlit.",
        "avatar_caption": "Open the full portrait to see the whole artwork.",
        "view_portrait": "🔍 View full portrait",
        "site_title": "Michael's portfolio",
        "site_caption": (
            "Three course projects and a competition project: AI, web, "
            "reinforcement learning and campus life."
        ),
        "tab_about": "About Me",
        "tab_projects": "My Projects",
        "tab_competition": "🏆 Competition Project",
        "about_header": "Hi, I'm Michael",
        "about_p1": (
            "I'm a first-year university student, and I learn by building. "
            "Most of my projects start as a rough idea, get a first working "
            "version with AI as a pair programmer, and then I go back and "
            "read the code until I understand every line. That loop is what "
            "**Vibe Coding** means to me."
        ),
        "about_p2": (
            "My main interest is **artificial intelligence**, especially "
            "**reinforcement learning**: teaching an agent by letting it try, "
            "fail and improve. I also enjoy small web projects, because "
            "finishing something and sharing a link feels great."
        ),
        "learning_header": "What I'm learning",
        "learning_list": (
            "- writing cleaner, more readable Python\n"
            "- building interfaces with Streamlit\n"
            "- calling LLM APIs safely (keys in `.env` files)\n"
            "- reinforcement learning with PPO and DQN\n"
            "- the front-end basics: HTML, CSS and JavaScript"
        ),
        "facts_header": "Quick facts",
        "metric_year": "Year at university",
        "metric_year_value": "1st",
        "metric_projects": "Course projects",
        "metric_projects_value": "3",
        "metric_topic": "Favourite topic",
        "metric_topic_value": "RL",
        "about_site_header": "About this site",
        "about_site_text": (
            "The project list is a Python **list of dictionaries**. A "
            "`selectbox` filters it, `st.columns` and "
            "`st.container(border=True)` draw the cards, and "
            "`st.session_state` remembers which project is open."
        ),
        "projects_header": "My Projects",
        "projects_intro": (
            "Filter the list by category, then click a button to read the "
            "full story of a project."
        ),
        "filter_label": "Filter by category",
        "count": "Showing {shown} of {total} projects.",
        "empty": "There are no projects in this category yet.",
        "missing_image": "Add a screenshot at `{path}` to show it here.",
        "expander": "A highlight from this build",
        "read_story": "Read the full story",
        "full_story": "Full story: {title}",
        "learned": "What I learned:",
        "next": "What's next:",
        "hidden_note": (
            "This project is hidden by the current filter, but your selection "
            "is remembered."
        ),
        "competition_header": "Competition Project",
        "competition_intro": (
            "A team project built for the 2026 AI Vibe Coding Competition."
        ),
        "competition_tagline": "2026 AI Vibe Coding Competition · Campus life",
        "competition_title": "Today's Reckoning (今日对账)",
        "competition_description": (
            "A 30-second nightly check-in that turns one sentence about your "
            "day into verifiable entries, then returns an empathetic testimony "
            "and one prescription for tomorrow.\n\nIn this two-person team "
            "project, I led the backend: data models, the AI pipeline, prompt "
            "integration, API contracts, offline tests and version iteration. "
            "My teammate led product direction, persona and review prompts, "
            "the front end, trial feedback, real-model testing, narrow-screen "
            "checks and final acceptance. We shared product discussion, the "
            "user journey, front-end integration and product usage testing, "
            "where we each found problems and iterated."
        ),
        "competition_contribution_header": "My contribution",
        "competition_contribution": (
            "- **Backend & data model:** the program, entries, validation, "
            "and the rule that durations may only come from the user's own "
            "words.\n"
            "- **AI pipeline & contracts:** parsing, follow-up questions, "
            "JSON repair, prompt integration, API contracts and version "
            "iteration.\n"
            "- **Testing & iteration:** I built the 123-test offline suite. "
            "Product usage testing was shared: we each used the app, found "
            "problems and improved it. My teammate led trial feedback, "
            "real-model testing, narrow-screen checks and final acceptance."
        ),
        "competition_try": "🚀 Try 'Today's Reckoning' live",
        "competition_readme": "📄 README",
        "competition_log": "🧠 AI collaboration log",
        "competition_access": "Live demo access code: `{code}`",
        "competition_video": "🎬 Watch the 1-minute demo",
        "competition_video_note": (
            "Pre-recorded walkthrough — no live API wait."
        ),
        "competition_missing_image": (
            "Add a cover image at `images/todays_reckoning.png`."
        ),
        "tag_team": "🏆 Team Project",
        "tag_streamlit": "Streamlit",
        "tag_api": "DeepSeek API",
        "tag_live": "Live Demo",
        "contact_header": "Contact",
        "contact_intro": (
            "Open to feedback, collaboration, or a chat about AI."
        ),
        "close": "Close",
        "footer": "© 2026 Michael · Built with Python and Streamlit.",
    },
    "zh": {
        "language_button": "English",
        "sidebar_caption": "大一学生 · Vibe Coding 爱好者",
        "sidebar_intro": (
            "你好，我是 **Michael**。我是一名大一学生，热爱 **Vibe Coding** "
            "和 **AI**。我喜欢把小小的想法变成能运行的应用，也在动手做真实"
            "项目的时候学得最快。"
        ),
        "tech_stack_header": "技术栈",
        "sidebar_footer": "用 Python 和 Streamlit 构建。",
        "avatar_caption": "打开完整画像，查看整幅原画。",
        "view_portrait": "🔍 查看完整画像",
        "site_title": "Michael 的作品集",
        "site_caption": "三个课程项目加一个竞赛项目：AI、网页、强化学习与校园生活。",
        "tab_about": "关于我",
        "tab_projects": "我的项目",
        "tab_competition": "🏆 竞赛项目",
        "about_header": "你好，我是 Michael",
        "about_p1": (
            "我是一名大一学生，习惯在动手实践中学东西。我的项目大多从一个"
            "粗糙的想法开始，先用 AI 当结对程序员做出第一个能运行的版本，"
            "然后再回头读代码，直到理解每一行。这个循环就是我所理解的 "
            "**Vibe Coding**。"
        ),
        "about_p2": (
            "我最大的兴趣是 **人工智能**，尤其是 **强化学习**：让智能体在"
            "尝试、失败和改进中学习。我也喜欢做小的网页项目，因为完成一个"
            "东西、把链接分享出去的感觉很棒。"
        ),
        "learning_header": "我正在学习",
        "learning_list": (
            "- 写更干净、更易读的 Python\n"
            "- 用 Streamlit 搭建界面\n"
            "- 安全地调用大模型 API（密钥放在 `.env` 文件里）\n"
            "- 用 PPO 和 DQN 做强化学习\n"
            "- 前端基础：HTML、CSS 和 JavaScript"
        ),
        "facts_header": "快速了解",
        "metric_year": "大学年级",
        "metric_year_value": "大一",
        "metric_projects": "课程项目",
        "metric_projects_value": "3",
        "metric_topic": "最喜欢的主题",
        "metric_topic_value": "强化学习",
        "about_site_header": "关于这个网站",
        "about_site_text": (
            "项目列表是一个 Python **字典列表**。`selectbox` 负责筛选，"
            "`st.columns` 和 `st.container(border=True)` 画出卡片，"
            "`st.session_state` 记住当前打开的是哪个项目。"
        ),
        "projects_header": "我的项目",
        "projects_intro": "按分类筛选列表，然后点击按钮查看项目的完整介绍。",
        "filter_label": "按分类筛选",
        "count": "正在显示 {shown} / {total} 个项目。",
        "empty": "这个分类下还没有项目。",
        "missing_image": "把截图放到 `{path}`，这里就会显示图片。",
        "expander": "这个项目的一个亮点",
        "read_story": "查看完整介绍",
        "full_story": "完整介绍：{title}",
        "learned": "我学到了：",
        "next": "下一步：",
        "hidden_note": "这个项目被当前筛选隐藏了，但你的选择仍然被保留。",
        "competition_header": "竞赛项目",
        "competition_intro": "我和队友为 2026 AI Vibe Coding 大赛做的一个合作项目。",
        "competition_tagline": "2026 AI Vibe Coding 大赛 · 校园生活",
        "competition_title": "今日对账 (Today's Reckoning)",
        "competition_description": (
            "睡前用一句话交代今天，AI 把它拆成可核对的事项，再还你一段只"
            "承认事实的证词和一条明天的处方。\n\n在这个两人团队项目里，我主导"
            "后端：数据模型、AI 流水线、提示词接入、接口契约、离线测试和"
            "版本迭代；队友主导产品方向、人设与点评提示词、前端、试跑反馈、"
            "真实模型测试、窄屏检查和最终验收。产品讨论、User Journey、"
            "前端联调和产品使用测试由我们一起完成——我们各自在使用时发现"
            "问题，再一起改进。"
        ),
        "competition_contribution_header": "我负责的部分",
        "competition_contribution": (
            "- **后端与数据模型：** 程序、账目结构、校验，以及「时长只能"
            "来自用户原话」这条红线。\n"
            "- **AI 流水线与接口：** 拆解、追问、JSON 纠错、提示词接入、"
            "接口契约与版本迭代。\n"
            "- **测试与迭代：** 我搭建了 123 个离线测试；产品使用测试"
            "（User Journey）由我们一起完成，我们各自在使用时发现问题并"
            "改进；试跑反馈、真实模型测试、窄屏检查和最终验收由队友主导。"
        ),
        "competition_try": "🚀 在线体验「今日对账」",
        "competition_readme": "📄 双语 README",
        "competition_log": "🧠 AI 协作日志",
        "competition_access": "在线演示访问码：`{code}`",
        "competition_video": "🎬 观看 1 分钟演示",
        "competition_video_note": "录屏演示，无需等待实时 API。",
        "competition_missing_image": "把封面图放到 `images/todays_reckoning.png`。",
        "tag_team": "🏆 团队项目",
        "tag_streamlit": "Streamlit",
        "tag_api": "DeepSeek API",
        "tag_live": "在线演示",
        "contact_header": "联系方式",
        "contact_intro": "欢迎交流、反馈，或者一起聊聊 AI。",
        "close": "关闭",
        "footer": "© 2026 Michael · 用 Python 和 Streamlit 构建。",
    },
}

# The category codes stay in English for the data, but their labels change.
CATEGORY_LABELS = {
    "en": {"All": "All", "AI": "AI", "Web": "Web", "RL": "RL"},
    "zh": {"All": "全部", "AI": "AI", "Web": "网页", "RL": "强化学习"},
}

# The tech stack, translated item by item.
TECH_STACK = {
    "en": [
        "Python",
        "Streamlit",
        "HTML / CSS / JS",
        "APIs",
        "Reinforcement Learning",
    ],
    "zh": [
        "Python",
        "Streamlit",
        "HTML / CSS / JS",
        "API",
        "强化学习",
    ],
}

# "t" is a shortcut for the chosen language, so the code below can simply
# say t["site_title"] instead of TEXT[lang]["site_title"].
t = TEXT[lang]


def localized(project, field):
    """Return one project field in the current language.

    Chinese text lives next to the English text with a "_zh" suffix, for
    example "title" and "title_zh". If a translation is missing, the English
    text is used instead.
    """
    if lang == "zh":
        return project.get(field + "_zh", project[field])
    return project[field]


@st.dialog("Michael · Forever Young", width="medium")
def show_portrait_dialog():
    """Show the full artwork in a modal window.

    Streamlit dialogs always have a close X in their top-right corner. The
    visitor can also press Esc, click outside the dialog, or use the button
    below, so there is always an easy way out.
    """
    st.image(AVATAR_PATH, width="stretch")
    if st.button(t["close"], key="close_portrait", width="stretch"):
        st.rerun()


# ---------------------------------------------------------------------------
# 4. LOOK AND FEEL
# ---------------------------------------------------------------------------
# This is the only CSS in the app. It styles four things: the big gradient
# hero title, the round sidebar photo, the project cards, and the contact
# banner. All of it is injected with st.markdown, so no extra package is
# needed.
STYLES = """
<style>
/* ---------- Hero title: big gradient text ---------- */
.hero-title {
    font-family: "Segoe UI", "Microsoft YaHei", system-ui, -apple-system, sans-serif !important;
    font-size: clamp(2.7rem, 5.2vw, 4.2rem) !important;
    font-weight: 800 !important;
    line-height: 1.08 !important;
    letter-spacing: -0.02em !important;
    margin: 0 !important;
    padding: 0 !important;
    display: inline-block !important;
    background: linear-gradient(100deg, #4f46e5 0%, #9333ea 55%, #0ea5e9 100%) !important;
    -webkit-background-clip: text !important;
    background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    color: transparent !important;
}
.hero-subtitle {
    color: #64748b !important;
    font-size: 1.05rem !important;
    margin: 0.65rem 0 0.3rem 0 !important;
}

/* ---------- Sidebar avatar: rounded square ---------- */
/* The portrait is wider than it is tall, so these rules crop it into a
   176 x 176 rounded square. Clicking it opens the full artwork. */
[data-testid="stSidebar"] [data-testid="stImage"] img {
    width: 176px !important;
    height: 176px !important;
    object-fit: cover;
    object-position: center;
    border-radius: 24px;
    border: 3px solid #ffffff;
    box-shadow: 0 10px 24px rgba(79, 70, 229, 0.18);
}

/* ---------- Project cards ---------- */
[data-testid="stImage"] img {
    border-radius: 12px;
}
.card-title {
    font-family: "Segoe UI", "Microsoft YaHei", system-ui, sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    line-height: 1.3;
    margin: 0.65rem 0 0.35rem 0;
}
.category-pill {
    display: inline-block;
    padding: 0.12rem 0.6rem;
    border-radius: 999px;
    background: #eef2ff;
    color: #4f46e5;
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.04em;
}

/* ---------- Competition project ---------- */
.tag-row {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin: 0 0 10px 0;
}
.tag {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 999px;
    background: #eef2ff;
    color: #4338ca;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.02em;
}
.tag-team {
    background: #fef3c7;
    color: #92400e;
}
.comp-title {
    font-family: "Segoe UI", "Microsoft YaHei", system-ui, sans-serif;
    font-size: 1.55rem;
    font-weight: 800;
    line-height: 1.25;
    margin: 0 0 4px 0;
}
.comp-sub {
    color: #64748b;
    font-size: 0.9rem;
    margin: 0 0 10px 0;
}

/* ---------- Contact banner ---------- */
.contact-wrap {
    margin: 0.9rem 0 1.2rem 0;
}
.contact-item {
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.65rem 1.1rem;
    margin: 0 0.6rem 0.6rem 0;
    border: 1px solid #e2e8f0;
    border-radius: 999px;
    background: #f8fafc;
    color: #1f2430 !important;
    text-decoration: none !important;
    font-weight: 600;
    font-size: 0.95rem;
    transition: all 0.15s ease;
}
.contact-item:hover {
    background: #eef2ff;
    border-color: #c7d2fe;
    transform: translateY(-1px);
}
.contact-item svg {
    color: #4f46e5;
    flex-shrink: 0;
}

/* ---------- Tabs: browser-style buttons ---------- */
[data-testid="stTabs"] [role="tablist"] {
    gap: 4px !important;
    width: fit-content !important;
    padding: 4px !important;
    border: 1px solid #e2e8f0 !important;
    border-radius: 12px !important;
    background: #eef2f7 !important;
}
[data-testid="stTabs"] [role="tab"] {
    height: auto !important;
    padding: 7px 16px !important;
    border: none !important;
    border-radius: 9px !important;
    background: transparent !important;
    color: #475569 !important;
    font-weight: 600 !important;
}
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    background: #ffffff !important;
    color: #0f172a !important;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.16) !important;
}
[data-testid="stTabs"] [role="tab"]:hover {
    background: rgba(255, 255, 255, 0.65) !important;
}
[data-testid="stTabs"] [role="tab"]::after,
[data-testid="stTabs"] [role="tablist"]::after {
    display: none !important;
}
</style>
"""

st.markdown(STYLES, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# 5. SIDEBAR - photo, introduction, tech stack and the language button
# ---------------------------------------------------------------------------
with st.sidebar:
    # The profile photo. The CSS in section 4 crops it into a rounded square.
    # The button opens a modal with the full artwork and a close X.
    if os.path.exists(AVATAR_PATH):
        with st.container(horizontal_alignment="center"):
            st.image(AVATAR_PATH, width=176)
            if st.button(t["view_portrait"], key="open_portrait"):
                show_portrait_dialog()
            st.caption(t["avatar_caption"])

    st.title("Michael")
    st.caption(t["sidebar_caption"])

    # One click switches the language, then reruns the page so that every
    # label is drawn again in the new language.
    if st.button(t["language_button"], key="language_toggle"):
        st.session_state["language"] = "zh" if lang == "en" else "en"
        st.rerun()

    st.write(t["sidebar_intro"])

    # One bullet per item, drawn in a simple loop.
    st.subheader(t["tech_stack_header"])
    for skill in TECH_STACK[lang]:
        st.markdown(f"- {skill}")

    st.caption(t["sidebar_footer"])

# ---------------------------------------------------------------------------
# 6. MAIN PAGE - hero title, tabs and project cards
# ---------------------------------------------------------------------------
# The big gradient title. st.markdown lets us use our own HTML and CSS here.
st.markdown(
    f"""
    <h1 class="hero-title">{t["site_title"]}</h1>
    <p class="hero-subtitle">{t["site_caption"]}</p>
    """,
    unsafe_allow_html=True,
)

about_tab, projects_tab, competition_tab = st.tabs(
    [t["tab_about"], t["tab_projects"], t["tab_competition"]]
)

# --- 6a. "About Me" tab ----------------------------------------------------
with about_tab:
    # Two columns: a wide one for the text, a narrow one for quick facts.
    intro_column, facts_column = st.columns([3, 2], gap="large")

    with intro_column:
        st.header(t["about_header"])
        st.write(t["about_p1"])
        st.write(t["about_p2"])

        st.subheader(t["learning_header"])
        st.markdown(t["learning_list"])

    with facts_column:
        # A bordered container is a simple way to make a small facts panel.
        with st.container(border=True):
            st.subheader(t["facts_header"])
            st.metric(t["metric_year"], t["metric_year_value"])
            st.metric(t["metric_projects"], t["metric_projects_value"])
            st.metric(t["metric_topic"], t["metric_topic_value"])

        with st.container(border=True):
            st.subheader(t["about_site_header"])
            st.write(t["about_site_text"])

# --- 6b. "My Projects" tab -------------------------------------------------
with projects_tab:
    st.header(t["projects_header"])
    st.write(t["projects_intro"])

    # The selectbox gets its own narrow column so it does not stretch across
    # the whole page. key="category_filter" makes the choice survive reruns.
    filter_column, count_column = st.columns([1, 2])

    with filter_column:
        # The options stay "All", "AI", "Web", "RL" in both languages;
        # format_func only changes the text that is displayed.
        chosen_category = st.selectbox(
            t["filter_label"],
            CATEGORY_OPTIONS,
            format_func=lambda category: CATEGORY_LABELS[lang][category],
            key="category_filter",
        )

    # Build the list of projects that match the choice above.
    visible_projects = []
    for project in PROJECTS:
        if chosen_category == "All" or project["category"] == chosen_category:
            visible_projects.append(project)

    with count_column:
        st.caption(
            t["count"].format(
                shown=len(visible_projects),
                total=len(PROJECTS),
            )
        )

    # --- 6c. The grid of project cards -----------------------------------
    if len(visible_projects) == 0:
        st.info(t["empty"])
    else:
        # Two equal columns. With three projects, the grid becomes
        # two cards on the first row and one card on the second row.
        columns = st.columns(2)

        for position, project in enumerate(visible_projects):
            # The % operator sends cards 1, 3, 5... left and 2, 4, 6... right.
            with columns[position % 2]:
                # border=True draws the outline that makes each card distinct.
                with st.container(border=True):
                    # Show the screenshot if the file exists.
                    # width="stretch" fills the card. Older Streamlit versions
                    # used use_column_width=True for this; that parameter was
                    # removed (it now does nothing), so width="stretch" is the
                    # current way to get the same result.
                    if os.path.exists(project["image_path"]):
                        st.image(project["image_path"], width="stretch")
                    else:
                        st.caption(
                            t["missing_image"].format(
                                path=project["image_path"]
                            )
                        )

                    # The emoji and the CSS margin above give the title some
                    # breathing room under the image.
                    card_title = (
                        f'{project["icon"]} {localized(project, "title")}'
                    )
                    st.markdown(
                        f'<div class="card-title">{card_title}</div>',
                        unsafe_allow_html=True,
                    )
                    st.markdown(
                        f'<span class="category-pill">'
                        f'{CATEGORY_LABELS[lang][project["category"]]}'
                        f"</span>",
                        unsafe_allow_html=True,
                    )
                    st.write(localized(project, "description"))

                    # The expander is collapsed by default and opens on click.
                    # Its open/closed state also survives normal reruns.
                    with st.expander(t["expander"]):
                        st.write(localized(project, "highlight"))

                    # Clicking this button saves the project title in session
                    # state. The panel below is drawn later in the same run,
                    # so it appears immediately without an extra rerun.
                    # The key uses the English title, so it stays the same
                    # when the language changes.
                    if st.button(
                        t["read_story"],
                        key=f"full_story_{project['title']}",
                    ):
                        st.session_state["selected_project"] = project["title"]
                        st.session_state["scroll_to_detail"] = True
                        st.session_state["scroll_serial"] += 1

    # --- 6d. Full story panel ---------------------------------------------
    # This panel is controlled by st.session_state, so it keeps its content
    # across every rerun, including changes to the category filter.
    selected_title = st.session_state["selected_project"]

    if selected_title is not None:
        # Find the matching dictionary again (PROJECTS is the only source).
        selected_project = None
        for project in PROJECTS:
            if project["title"] == selected_title:
                selected_project = project

        if selected_project is not None:
            # Invisible anchor: the browser scrolls here after a card click.
            st.markdown(
                '<div id="project-detail"></div>',
                unsafe_allow_html=True,
            )
            st.subheader(
                t["full_story"].format(
                    title=localized(selected_project, "title")
                )
            )

            with st.container(border=True):
                st.caption(
                    f"{selected_project['icon']} "
                    f"{CATEGORY_LABELS[lang][selected_project['category']]} · "
                    f"{localized(selected_project, 'tools')}"
                )
                st.write(localized(selected_project, "description"))
                st.write(
                    f"**{t['learned']}** "
                    f"{localized(selected_project, 'learned')}"
                )
                st.write(
                    f"**{t['next']}** "
                    f"{localized(selected_project, 'next_step')}"
                )

                # If the visitor filtered this project out, say so. The
                # selection is still remembered, which is the point of state.
                if (
                    chosen_category != "All"
                    and selected_project["category"] != chosen_category
                ):
                    st.caption(t["hidden_note"])

                # Reset the saved choice and rerun so the panel closes.
                if st.button(t["close"], key="close_full_story"):
                    st.session_state["selected_project"] = None
                    st.rerun()

            # After the panel is drawn, ask the browser to scroll to it.
            # The container key changes on every click, so Streamlit mounts a
            # fresh HTML element and the script runs again even when the
            # previous project's panel is still open.
            if st.session_state["scroll_to_detail"]:
                with st.container(
                    key=f"detail-scroll-{st.session_state['scroll_serial']}"
                ):
                    st.html(
                        """
                        <script>
                        setTimeout(function () {
                            var el = document.getElementById("project-detail");
                            if (el) {
                                el.scrollIntoView({
                                    behavior: "smooth",
                                    block: "start"
                                });
                            }
                        }, 150);
                        </script>
                        """,
                        unsafe_allow_javascript=True,
                    )
                st.session_state["scroll_to_detail"] = False

# --- 6e. "Competition Project" tab -----------------------------------------
with competition_tab:
    st.header(t["competition_header"])
    st.write(t["competition_intro"])

    # One large bordered card: the cover and my contribution on the left,
    # the story and the links on the right.
    with st.container(border=True):
        cover_column, detail_column = st.columns([1, 1.1], gap="large")

        with cover_column:
            if os.path.exists(COMPETITION_IMAGE):
                st.image(COMPETITION_IMAGE, width="stretch")
            else:
                st.caption(t["competition_missing_image"])

            # My role sits under the cover so the two columns stay balanced.
            st.markdown(f"**{t['competition_contribution_header']}**")
            st.markdown(t["competition_contribution"])

        with detail_column:
            # Small highlight pills: team, stack, live demo.
            st.markdown(
                f'<div class="tag-row">'
                f'<span class="tag tag-team">{t["tag_team"]}</span>'
                f'<span class="tag">{t["tag_streamlit"]}</span>'
                f'<span class="tag">{t["tag_api"]}</span>'
                f'<span class="tag">{t["tag_live"]}</span>'
                f"</div>",
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="comp-title">{t["competition_title"]}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="comp-sub">{t["competition_tagline"]}</div>',
                unsafe_allow_html=True,
            )
            st.write(t["competition_description"])

            # Primary action: open the live app. The access code is shown so
            # the visitor (or the teacher) can get in immediately.
            st.link_button(
                t["competition_try"],
                COMPETITION_URL,
                type="primary",
                width="stretch",
            )
            st.caption(
                t["competition_access"].format(code=COMPETITION_ACCESS_CODE)
            )

            # The external app calls a live API, so a 1-minute recording is
            # offered as a fast walkthrough for the teacher and visitors.
            st.link_button(
                t["competition_video"],
                COMPETITION_VIDEO_URL,
                width="stretch",
            )
            st.caption(t["competition_video_note"])

            # Two secondary buttons for the bilingual README and the AI log.
            doc_column_1, doc_column_2 = st.columns(2)
            with doc_column_1:
                st.link_button(
                    t["competition_readme"],
                    COMPETITION_README_URL,
                    width="stretch",
                )
            with doc_column_2:
                st.link_button(
                    t["competition_log"],
                    COMPETITION_LOG_URL,
                    width="stretch",
                )

# ---------------------------------------------------------------------------
# 7. CONTACT AND FOOTER
# ---------------------------------------------------------------------------
st.subheader(t["contact_header"])
st.caption(t["contact_intro"])

# Two pill-shaped links: a mailto address and GitHub (with the GitHub mark
# drawn as an inline SVG, so no icon package is needed).
st.markdown(
    f"""
    <div class="contact-wrap">
        <a class="contact-item" href="mailto:{CONTACT_EMAIL}">
            <svg viewBox="0 0 24 24" width="18" height="18" fill="none"
                 stroke="currentColor" stroke-width="2" stroke-linecap="round"
                 stroke-linejoin="round" aria-hidden="true">
                <rect x="3" y="5" width="18" height="14" rx="2"/>
                <path d="m3 7 9 6 9-6"/>
            </svg>
            <span>{CONTACT_EMAIL}</span>
        </a>
        <a class="contact-item" href="{GITHUB_URL}" target="_blank" rel="noopener">
            <svg viewBox="0 0 16 16" width="18" height="18" fill="currentColor" aria-hidden="true">
                <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/>
            </svg>
            <span>{GITHUB_LABEL}</span>
        </a>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption(t["footer"])
