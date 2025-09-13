# app.py
import streamlit as st
import pandas as pd
import plotly.express as px
import random
from datetime import datetime

# Set page configuration
st.set_page_config(
    page_title="Adaptive Learning Platform",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .card {
        background-color: #f0f2f6;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        border-left: 4px solid #1f77b4;
    }
    .flashcard {
        background: white;
        padding: 3rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        text-align: center;
        margin: 2rem 0;
        min-height: 300px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .success-badge {
        background-color: #28a745;
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: bold;
    }
    .review-badge {
        background-color: #ffc107;
        color: black;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'user_data' not in st.session_state:
    st.session_state.user_data = {
        'study_sessions': [],
        'current_session': None,
        'current_flashcards': [],
        'current_card_index': 0
    }

# Simulate AI functions
def generate_flashcards_from_text(text):
    """Simulate AI generating educational content from text"""
    sentences = [s.strip() for s in text.split('.') if len(s.strip()) > 20]
    flashcards = []
    
    concepts = [
        "machine learning", "neural networks", "data analysis", 
        "algorithm design", "programming concepts", "mathematical principles",
        "scientific theories", "historical events", "linguistic patterns"
    ]
    
    for i in range(min(5, len(sentences))):
        concept = random.choice(concepts)
        flashcards.append({
            'id': i + 1,
            'question': f"What is the main concept behind {concept}?",
            'answer': f"{concept.title()} involves {random.choice(['pattern recognition', 'data processing', 'complex calculations', 'theoretical frameworks'])} that enables {random.choice(['predictive analysis', 'intelligent behavior', 'efficient computation', 'theoretical understanding'])}.",
            'difficulty': random.choice(['easy', 'medium', 'hard']),
            'mastered': False
        })
    
    return flashcards

def generate_ai_recommendation(performance_data):
    """Generate personalized learning recommendations"""
    mastery_rate = performance_data['mastered'] / performance_data['total']
    
    if mastery_rate >= 0.8:
        return {
            'message': "🎉 Excellent mastery! You're ready for advanced topics.",
            'next_steps': ["Explore advanced materials", "Try practical applications", "Teach someone else"],
            'confidence': "high"
        }
    elif mastery_rate >= 0.5:
        return {
            'message': "📚 Good progress! Let's strengthen your understanding.",
            'next_steps': ["Review key concepts", "Practice with examples", "Create summary notes"],
            'confidence': "medium"
        }
    else:
        return {
            'message': "🔄 Let's focus on building stronger foundations.",
            'next_steps': ["Start with basics", "Watch tutorial videos", "Get 1:1 help"],
            'confidence': "low"
        }

# Main application layout
def main():
    # Header
    st.markdown('<h1 class="main-header">🧠 Adaptive Learning Platform</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("Navigation")
        menu_option = st.radio("Choose a section:", 
                              ["🏠 Dashboard", "📚 Study Session", "📊 Progress Analytics", "ℹ️ About"])
        
        st.header("Quick Stats")
        if st.session_state.user_data['study_sessions']:
            total_sessions = len(st.session_state.user_data['study_sessions'])
            avg_mastery = sum(s['mastery_percentage'] for s in st.session_state.user_data['study_sessions']) / total_sessions
            st.metric("Total Sessions", total_sessions)
            st.metric("Avg Mastery", f"{avg_mastery:.1f}%")
        else:
            st.info("Complete your first session to see stats here!")
    
    # Main content based on menu selection
    if menu_option == "🏠 Dashboard":
        show_dashboard()
    elif menu_option == "📚 Study Session":
        show_study_session()
    elif menu_option == "📊 Progress Analytics":
        show_analytics()
    elif menu_option == "ℹ️ About":
        show_about()

def show_dashboard():
    """Main dashboard view"""
    st.markdown("""
    ## Welcome to Your Personalized Learning Journey
    
    This AI-powered platform adapts to your learning style and provides personalized
    content recommendations based on your progress and performance.
    """)
    
    # Create columns for features
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📝 Document Processing")
        st.write("Upload or paste any learning material for AI analysis")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🎯 Adaptive Content")
        st.write("Get personalized flashcards and exercises tailored to your level")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📈 Progress Tracking")
        st.write("Monitor your learning journey with detailed analytics")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Start new session section
    st.markdown("---")
    st.subheader("Start New Learning Session")
    
    with st.form("new_session_form"):
        study_material = st.text_area("Paste your study material or notes:",
                                     height=150,
                                     placeholder="Paste textbook content, lecture notes, or any learning material here...")
        
        col1, col2 = st.columns(2)
        with col1:
            difficulty = st.selectbox("Select difficulty level:",
                                     ["Beginner", "Intermediate", "Advanced"])
        with col2:
            session_type = st.radio("Session type:",
                                   ["Flashcards", "Practice Questions", "Review Session"])
        
        if st.form_submit_button("🚀 Start Learning Session", use_container_width=True):
            if study_material.strip():
                with st.spinner("🤖 AI is creating your personalized learning content..."):
                    # Simulate AI processing
                    flashcards = generate_flashcards_from_text(study_material)
                    st.session_state.user_data['current_flashcards'] = flashcards
                    st.session_state.user_data['current_card_index'] = 0
                    st.session_state.user_data['current_session'] = {
                        'start_time': datetime.now(),
                        'difficulty': difficulty,
                        'type': session_type,
                        'material_preview': study_material[:100] + "..."
                    }
                    st.success("Session created successfully!")
                    st.rerun()
            else:
                st.error("Please provide some study material to get started.")

def show_study_session():
    """Interactive study session view"""
    if not st.session_state.user_data['current_flashcards']:
        st.warning("No active session. Start a new session from the Dashboard.")
        return
    
    flashcards = st.session_state.user_data['current_flashcards']
    current_index = st.session_state.user_data['current_card_index']
    
    if current_index >= len(flashcards):
        complete_session()
        return
    
    current_card = flashcards[current_index]
    
    # Progress bar
    progress = (current_index + 1) / len(flashcards)
    st.progress(progress, text=f"Card {current_index + 1} of {len(flashcards)}")
    
    # Flashcard display
    st.markdown(f'<div class="flashcard">', unsafe_allow_html=True)
    st.subheader(f"❓ {current_card['question']}")
    st.caption(f"Difficulty: {current_card['difficulty'].title()}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Answer reveal and navigation
    if st.button("👀 Reveal Answer", use_container_width=True):
        st.markdown(f'<div class="flashcard">', unsafe_allow_html=True)
        st.subheader("💡 Answer")
        st.write(current_card['answer'])
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.subheader("How well did you understand this?")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("✅ Mastered", use_container_width=True):
                flashcards[current_index]['mastered'] = True
                next_card()
        with col2:
            if st.button("🔄 Needs Review", use_container_width=True):
                flashcards[current_index]['mastered'] = False
                next_card()
        with col3:
            if st.button("⏭️ Skip", use_container_width=True):
                next_card()

def next_card():
    """Move to the next card in the session"""
    st.session_state.user_data['current_card_index'] += 1
    st.rerun()

def complete_session():
    """Complete the current study session and show results"""
    session = st.session_state.user_data['current_session']
    flashcards = st.session_state.user_data['current_flashcards']
    
    mastered = sum(1 for card in flashcards if card['mastered'])
    total = len(flashcards)
    mastery_percentage = (mastered / total) * 100
    
    # Save session results
    session_data = {
        'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
        'mastered': mastered,
        'total': total,
        'mastery_percentage': mastery_percentage,
        'duration_minutes': (datetime.now() - session['start_time']).seconds // 60,
        'difficulty': session['difficulty']
    }
    
    st.session_state.user_data['study_sessions'].append(session_data)
    
    # Show results
    st.balloons()
    st.success("🎉 Session Complete!")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Mastery Score", f"{mastered}/{total}")
    with col2:
        st.metric("Mastery Percentage", f"{mastery_percentage:.1f}%")
    with col3:
        st.metric("Session Duration", f"{session_data['duration_minutes']} min")
    
    # AI Recommendations
    st.markdown("---")
    st.subheader("🤖 Your Personalized Learning Recommendations")
    
    recommendation = generate_ai_recommendation({'mastered': mastered, 'total': total})
    
    st.info(recommendation['message'])
    
    st.write("**Recommended Next Steps:**")
    for step in recommendation['next_steps']:
        st.write(f"• {step}")
    
    # Navigation options
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📊 View Detailed Analytics", use_container_width=True):
            st.session_state.user_data['current_flashcards'] = []
            st.rerun()
    with col2:
        if st.button("🔄 Start New Session", use_container_width=True):
            st.session_state.user_data['current_flashcards'] = []
            st.session_state.user_data['current_card_index'] = 0
            st.rerun()

def show_analytics():
    """Progress analytics dashboard"""
    st.header("📊 Learning Progress Analytics")
    
    if not st.session_state.user_data['study_sessions']:
        st.info("Complete your first study session to see analytics here!")
        return
    
    sessions = st.session_state.user_data['study_sessions']
    
    # Create DataFrame for visualization
    df = pd.DataFrame(sessions)
    df['date'] = pd.to_datetime(df['date'])
    
    # Overall statistics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Sessions", len(sessions))
    with col2:
        avg_mastery = df['mastery_percentage'].mean()
        st.metric("Average Mastery", f"{avg_mastery:.1f}%")
    with col3:
        total_time = df['duration_minutes'].sum()
        st.metric("Total Study Time", f"{total_time} min")
    with col4:
        st.metric("Best Session", f"{df['mastery_percentage'].max():.1f}%")
    
    # Mastery trend chart
    st.subheader("Mastery Progress Over Time")
    fig = px.line(df, x='date', y='mastery_percentage', 
                  title="Your Learning Journey",
                  labels={'mastery_percentage': 'Mastery Percentage (%)', 'date': 'Session Date'})
    st.plotly_chart(fig, use_container_width=True)
    
    # Session history
    st.subheader("Session History")
    for i, session in enumerate(reversed(sessions)):
        with st.expander(f"Session {len(sessions)-i} - {session['date']}"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.write(f"**Mastery:** {session['mastery_percentage']:.1f}%")
            with col2:
                st.write(f"**Duration:** {session['duration_minutes']} min")
            with col3:
                st.write(f"**Difficulty:** {session['difficulty']}")

def show_about():
    """About page"""
    st.header("ℹ️ About Adaptive Learning Platform")
    
    st.markdown("""
    This platform uses AI to create personalized learning experiences that adapt to your needs.
    
    **Key Features:**
    - 📝 **Document Processing**: Analyze any learning material
    - 🎯 **Adaptive Content**: AI-generated personalized content
    - 📈 **Progress Tracking**: Detailed analytics and insights
    - 🤖 **AI Recommendations**: Personalized learning paths
    
    **Built With:**
    - Python 🐍
    - Streamlit 🎈
    - Plotly 📊
    - Simulated AI 🤖
    
    *This is a prototype developed for educational purposes and hackathon demonstration.*
    """)

if __name__ == "__main__":
    main()