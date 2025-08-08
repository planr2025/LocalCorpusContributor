import streamlit as st
import os
import importlib

def run():

    # ---------------- Page Configuration ----------------
    # st.set_page_config(page_title="Telugu Community App", layout="wide")

    # ---------------- Section Mapping ----------------
    SECTIONS = {
        "Stories Sharing": {
            "module": "stories_sharing",
            "icon": "📚",
            "description": "Share and discover Telugu stories"
        },
        "Proverb and Entertainment": {
            "module": "proverb_entertainment", 
            "icon": "🎭",
            "description": "Telugu proverbs and fun activities"
        },
        "Desi Meme Creator": {
            "module": "desi_meme_creator",
            "icon": "😄", 
            "description": "Create hilarious desi memes"
        },
        # "Cooking and Recipe": {
        #     "module": "cooking_recipe",
        #     "icon": "🍛",
        #     "description": "Traditional Telugu recipes"
        # },
        # "Landmarks and Historical Places": {
        #     "module": "landmarks_and_historical_places",
        #     "icon": "🏛️",
        #     "description": "Explore Telugu heritage sites"
        # },
    }

    # Initialize session state for sidebar
    if 'sidebar_open' not in st.session_state:
        st.session_state.sidebar_open = True

    # ---------------- Enhanced CSS Styling ----------------
    st.markdown(
        """
        <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
        
        /* Global App Styling */
        .stApp {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            font-family: 'Poppins', sans-serif;
        }
        
        /* Main content area */
        # .main .block-container {
        #     padding-top: 2rem;
        #     background: rgba(255, 255, 255, 0.95);
        #     border-radius: 20px;
        #     margin: 1rem;
        #     box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
        #     backdrop-filter: blur(10px);
        # }

         .main .block-container {
        padding: 2rem !important;
        background: rgba(255, 255, 255, 0.95);
        margin: 0rem !important;
        max-width: 100% !important;
        width: 100% !important;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
            backdrop-filter: blur(10px);
    }
        
        /* Headers */
        h1, h2, h3, h4, h5, h6 {
            color: #2c3e50;
            font-weight: 600;
        }
        
        h1 {
            background: linear-gradient(45deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-size: 2.5rem;
            text-align: center;
            margin-bottom: 2rem;
        }
        
        /* Simple Hamburger Button Styling */
        .stButton button[title="Toggle Menu"] {
            background: linear-gradient(45deg, #667eea, #764ba2) !important;
            color: white !important;
            border: none !important;
            border-radius: 50% !important;
            width: 50px !important;
            height: 50px !important;
            font-size: 20px !important;
            padding: 0 !important;
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3) !important;
            transition: all 0.3s ease !important;
        }
        
        .stButton button[title="Toggle Menu"]:hover {
            transform: scale(1.1) !important;
            box-shadow: 0 12px 35px rgba(102, 126, 234, 0.4) !important;
        }
        
        /* Enhanced Sidebar */
        .css-1d391kg {
            background: linear-gradient(180deg, #667eea 0%, #764ba2 100%) !important;
            border-right: none !important;
        }
        
        /* Custom sidebar button styling */
        .stButton button[data-testid*="nav_"] {
            background: rgba(255, 255, 255, 0.1) !important;
            border: 2px solid transparent !important;
            border-radius: 15px !important;
            color: white !important;
            padding: 15px 20px !important;
            margin: 8px 0 !important;
            transition: all 0.3s ease !important;
            text-align: left !important;
            width: 100% !important;
        }
        
        .stButton button[data-testid*="nav_"]:hover {
            background: rgba(255, 255, 255, 0.2) !important;
            border-color: rgba(255, 255, 255, 0.3) !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2) !important;
        }
        
        /* Sidebar Title */
        .sidebar-title {
            color: white;
            font-size: 24px;
            font-weight: 700;
            text-align: center;
            margin: 20px 0 30px 0;
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
        }
        
        /* Standard Streamlit Buttons */
        .stButton>button {
            background: linear-gradient(45deg, #667eea, #764ba2);
            color: white;
            border: none;
            border-radius: 12px;
            font-weight: 600;
            padding: 12px 24px;
            font-family: 'Poppins', sans-serif;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
            background: linear-gradient(45deg, #764ba2, #667eea);
        }
        
        /* Welcome Section */
        .welcome-section {
            text-align: center;
            padding: 40px 20px;
            background: linear-gradient(135deg, rgba(102, 126, 234, 0.1), rgba(118, 75, 162, 0.1));
            border-radius: 20px;
            margin: 20px 0;
            border: 2px solid rgba(102, 126, 234, 0.2);
        }
        
        .welcome-title {
            font-size: 2.5rem;
            font-weight: 700;
            background: linear-gradient(45deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 20px;
        }
        
        .welcome-subtitle {
            font-size: 1.2rem;
            color: #666;
            margin-bottom: 30px;
        }
        
        /* Hide Streamlit branding */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Mobile responsiveness */
        @media (max-width: 768px) {
            .hamburger-btn {
                width: 50px;
                height: 50px;
            }
            
            .main .block-container {
                margin: 0.5rem;
                padding: 1rem;
            }
            
            .welcome-title {
                font-size: 2rem;
            }
        }

        .css-1rs6os.edgvbvh3 {
        background-color:black;
    }

    button[data-testid="baseButton-headerNoPadding"] {
        background-color: black !important;
    }

    .logout-button{
         display: inline-block;
        padding: 12px 24px;
        background-color: #007bff;
        color: white;
        text-decoration: none;
        border-radius: 8px;
        font-weight: bold;
        font-size: 15px;
        margin-top: 20px;
        text-align: center;
        justify-content:center;
        width:50%;
        margin-left:25%;
        color: white !important; 
          text-decoration: none !important;
    }

    .logout-button:hover {
            background-color: #0056b3; /* Darker blue on hover */
            color: white !important;
    text-decoration: none !important;
           
        }



        div[data-testid="stSidebarUserContent"] {
    background-image: url('https://images.unsplash.com/photo-1503264116251-35a269479413?ixlib=rb-4.0.3&auto=format&fit=crop&w=1950&q=80');
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    border-radius: 10px;
    padding: 15px;
    color: white !important;  
}

        </style>
        """,
        unsafe_allow_html=True,
    )

    # ---------------- Hamburger Button (Simple Toggle) ----------------
    # col1, col2, col3 = st.columns([1, 8, 1])
    # with col1:
    #     if st.button("☰" if st.session_state.sidebar_open else "☰", 
    #                  key="hamburger_toggle", 
    #                  help="Toggle Menu"):
    #         st.session_state.sidebar_open = not st.session_state.sidebar_open
    #         st.rerun()

    # ---------------- Enhanced Sidebar ----------------


    username = st.session_state.get("username", "User")
    display_name = username if len(username) <= 7 else username[:7] + "..."
    
    if st.session_state.sidebar_open:
        with st.sidebar:

            st.markdown(f"""
                <style>
                .profile-container {{
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    margin-top: 20px;
                }}

                .profile-button {{
                    background-color: #f0f0f0;
                    border: none;
                    border-radius: 50%;
                    width: 60px;
                    height: 60px;
                    font-size: 36px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    cursor: pointer;
                    transition: background-color 0.3s;
                }}

                .profile-button:hover {{
                    background-color: #d0d0d0;
                }}

                .username-text {{
                        margin-top: 10px;
                        font-weight: bold;
                        color: white;
                        background-color: rgba(135, 206, 235, 0.3);
                        padding: 5px 10px;
                        border-radius: 8px;
                        width:60%;
                        text-align:center;
                }}
                        
                        
                </style>

                <div class="profile-container">
                    <div class="profile-button">👤</div>
                    <div class="username-text">Hello,{display_name}</div>
                </div>
            """, unsafe_allow_html=True)

            st.markdown('<div class="sidebar-title">📚 Telugu Community</div>', unsafe_allow_html=True)
            
            # Initialize selected section
            if 'selected_section' not in st.session_state:
                st.session_state.selected_section = list(SECTIONS.keys())[0]
            
            # Custom radio buttons
            st.markdown('<div class="custom-radio-container">', unsafe_allow_html=True)
            
            for section_name, section_info in SECTIONS.items():
                active_class = "active" if st.session_state.selected_section == section_name else ""
                
                if st.button(
                    f"{section_info['icon']} {section_name}",
                    key=f"radio_{section_name}",
                    help=section_info['description'],
                    use_container_width=True
                ):
                    st.session_state.selected_section = section_name
                    st.rerun()
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("---")

            st.markdown(
    """
    <a href="/" target="_self" class="logout-button">
        🚪 Logout
    </a>
    """,
    unsafe_allow_html=True
)


            # Add some footer info
            st.markdown("---")
            st.markdown(
                """
                <div style='text-align: center; color: rgba(255,255,255,0.7); font-size: 12px;'>
                    <p>🌟 Celebrating Telugu Culture</p>
                    <p>Made with ❤️ for the Community</p>
                </div>
                """, 
                unsafe_allow_html=True
            )

    # ---------------- Main Content Area ----------------
    # Get selected section (fallback to first section if none selected)
    selected_section = st.session_state.get('selected_section', list(SECTIONS.keys())[0])

    # Welcome message when no specific section is active
    if not hasattr(st.session_state, 'selected_section'):
        st.markdown(
            """
            <div class="welcome-section">
                <div class="welcome-title">🙏 Telugu Community App లోకి స్వాగతం</div>
                <div class="welcome-subtitle">Connect, Share, and Celebrate Telugu Culture Together</div>
                <p style="color: #666; font-size: 1.1rem; max-width: 800px; margin: 0 auto;">
                    Explore our rich collection of stories, proverbs, recipes, and cultural heritage. 
                    Use the menu on the left to navigate through different sections of our community platform.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------------- Import and Run Selected Section Module ----------------
    module_name = SECTIONS[selected_section]["module"]
    function_name = f"{module_name}_app"

    try:
        # Dynamically import the section module
        section_module = importlib.import_module(f"sections.{module_name}")
        
        # Try to get the expected function from the module
        section_app_function = getattr(section_module, function_name)
        
        # Call the app function
        section_app_function()

    except ModuleNotFoundError:
        st.error(f"❌ Module `sections.{module_name}` not found.")
        st.info("💡 Make sure you have created the module file in the 'sections' directory.")
        
    except AttributeError:
        st.error(f"❌ Function `{function_name}()` is missing in `{module_name}.py`.")
        st.info(f"💡 Add this function to your module:\n```python\ndef {function_name}():\n    st.title('{selected_section}')\n    st.write('Content for {selected_section}')\n```")
        
    except Exception as e:
        st.error(f"❌ Failed to load the {selected_section} section due to an unexpected error.")
        with st.expander("View Error Details"):
            st.exception(e)

