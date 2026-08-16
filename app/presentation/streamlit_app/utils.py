import os
import textwrap

def load_css(file_name):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, file_name)
    with open(file_path) as f:
        return f"<style>{f.read()}</style>"

def metric_card(title, value, subtitle, icon_svg, color_class):
    return f"""
    <div class="metric-card">
        <div class="metric-icon-container {color_class}">
            {icon_svg}
        </div>
        <div class="metric-content">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-subtitle">{subtitle}</div>
        </div>
    </div>
    """

def horizontal_bar(label, percentage, color="#7c3aed"):
    return f"""
    <div class="progress-row">
        <div class="progress-label">{label}</div>
        <div class="progress-bar-container">
            <div class="progress-bar-fill" style="width: {percentage}%; background-color: {color};"></div>
        </div>
        <div class="progress-value">{percentage}%</div>
    </div>
    """

def circular_progress(score, label="Good 👏", sublabel="You're on the right track.<br>Keep improving!"):
    # A simple SVG circular progress
    circumference = 2 * 3.14159 * 60
    offset = circumference - (score / 100) * circumference
    
    return f"""
    <div class="circular-progress-wrapper" style="flex-direction: column;">
        <svg width="150" height="150" viewBox="0 0 150 150">
            <circle cx="75" cy="75" r="60" fill="none" stroke="#edf2f7" stroke-width="12" />
            <circle cx="75" cy="75" r="60" fill="none" stroke="#7c3aed" stroke-width="12" 
                    stroke-dasharray="{circumference}" stroke-dashoffset="{offset}" 
                    stroke-linecap="round" transform="rotate(-90 75 75)" />
            <text x="75" y="65" text-anchor="middle" dominant-baseline="middle" font-size="32" font-weight="bold" fill="#1a202c">{score}</text>
            <text x="75" y="95" text-anchor="middle" dominant-baseline="middle" font-size="16" fill="#718096">/100</text>
        </svg>
        <div style="text-align: center; margin-top: 10px;">
            <div style="color: #16a34a; font-weight: 600; font-size: 16px; margin-bottom: 4px;">{label}</div>
            <div style="color: #718096; font-size: 12px; line-height: 1.4;">{sublabel}</div>
        </div>
    </div>
    """

def quick_action(label, icon_svg, color_class):
    return f"""
    <button class="quick-action-btn {color_class}">
        {icon_svg}
        {label}
    </button>
    """

def resume_list_item(filename, date, score):
    score_class = "text-green-score" if score >= 75 else "text-orange-score"
    
    return f"""
    <div class="list-item">
        <div class="list-icon">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
        </div>
        <div class="list-content">
            <div class="list-title">{filename}</div>
            <div class="list-subtitle">Analyzed on {date}</div>
        </div>
        <div class="list-score {score_class}">{score}/100</div>
    </div>
    """

def interview_list_item(tag, tag_class, title, date, questions, score):
    score_class = "text-green-score" if score >= 75 else "text-orange-score"
    # Mapping simple colors to hex for inline style of tag, or we just rely on CSS
    tag_style = ""
    if tag == "DSA": tag_style = "background-color: #ffedd5; color: #ea580c;"
    elif tag == "Java": tag_style = "background-color: #e0f2fe; color: #0284c7;"
    elif tag == "HR": tag_style = "background-color: #f3e8ff; color: #7c3aed;"
    
    return f"""
    <div class="list-item">
        <div class="list-icon-tag" style="{tag_style}">
            {tag}
        </div>
        <div class="list-content">
            <div class="list-title">{title}</div>
            <div class="list-subtitle">{date} • {questions} Questions</div>
        </div>
        <div class="list-score {score_class}">{score}%<br><span style="font-size: 10px; font-weight: 400; color: #718096;">Score</span></div>
    </div>
    """

def quote_block(quote, author):
    return f"""
    <div class="quote-block">
        <div class="quote-icon">“</div>
        <div class="quote-text">{quote}</div>
        <div class="quote-author">- {author}</div>
    </div>
    """

def top_bar(user_name, initial):
    return f"""
    <div class="top-bar">
        <div class="user-profile" style="margin-left: auto;">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#4a5568" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-right: 16px;"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"></path><path d="M13.73 21a2 2 0 0 1-3.46 0"></path></svg>
            <div class="user-avatar">{initial}</div>
            <div class="user-name">{user_name} <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-left:4px;"><polyline points="6 9 12 15 18 9"></polyline></svg></div>
        </div>
    </div>
    <div class="page-title" style="margin-bottom: 24px;">
        <h1>Dashboard</h1>
        <div class="page-subtitle">Welcome back, {user_name}! Track your progress and improve your skills.</div>
    </div>
    """

def custom_sidebar():
    html_content = """
    <div style="padding-top: 0px;">
        <div class="sidebar-logo-container">
            <div class="sidebar-logo-icon">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
            </div>
            ATS +<br>Interview Trainer
        </div>
        
        <div class="sidebar-menu-item active">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>
            Dashboard
        </div>
        <div class="sidebar-menu-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline></svg>
            Resume Analyzer
        </div>
        <div class="sidebar-menu-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
            ATS Score
        </div>
        <div class="sidebar-menu-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path><polyline points="16 17 21 12 16 7"></polyline><line x1="21" y1="12" x2="9" y2="12"></line></svg>
            Resume Improvement
        </div>
        <div class="sidebar-menu-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg>
            Interview Questions
        </div>
        
        <hr style="border-color: #374151; margin: 20px 0;">
        
        <div class="sidebar-menu-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
            History
        </div>
        <div class="sidebar-menu-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path></svg>
            Saved Resumes
        </div>
        <div class="sidebar-menu-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg>
            Profile
        </div>
        <div class="sidebar-menu-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>
            Settings
        </div>
        
        <hr style="border-color: #374151; margin: 20px 0;">
        
        <div class="sidebar-menu-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path><polyline points="16 17 21 12 16 7"></polyline><line x1="21" y1="12" x2="9" y2="12"></line></svg>
            Logout
        </div>
        
        <div class="sidebar-promo-card">
            <div class="sidebar-promo-icon" style="display: flex; justify-content: center; margin-bottom: 12px;">
                <div style="border: 2px solid #fbbf24; border-radius: 50%; width: 48px; height: 48px; display: flex; align-items: center; justify-content: center;">
                    <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#fbbf24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"></path><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"></path><path d="M4 22h16"></path><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"></path><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"></path><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"></path></svg>
                </div>
            </div>
            <div class="sidebar-promo-title">Keep Practicing!</div>
            <div class="sidebar-promo-text">Consistency is the key<br>to your success.</div>
        </div>
    </div>
    """
    return "".join(line.strip() for line in html_content.splitlines())
