# import streamlit as st
# import os
# import importlib

# # Page Configuration
# st.set_page_config(page_title="Telugu Community App", layout="wide")

# # Section names mapped to their module filenames
# SECTIONS = {
#     "Stories Sharing": "stories_sharing",
#     "Proverb and Entertainment": "proverb_entertainment",
#     "Desi Meme Creator": "desi_meme_creator",
#     "Cooking and Recipe": "cooking_recipe",
#     "Landmarks and Historical Places": "landmarks_and_historical_places",
# }

# st.markdown(
#     """
#     <style>
#     .stApp {
#         background-color: #FFFFFF;
#         color: #000000;
#     }
#     h1, h2, h3, h4, h5, h6 {
#         color: #1E90FF;
#     }
#     .stButton>button {
#         background-color: #1E90FF;
#         color: white;
#         border: None;
#         border-radius: 6px;
#         font-weight: bold;
#         padding: 0.4em 1em;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # Sidebar Section Selector
# st.sidebar.title("📚 Sections")
# selected_section = st.sidebar.radio("Go to", list(SECTIONS.keys()))

# # Import and run the appropriate section module
# module_name = SECTIONS[selected_section]
# try:
#     section_module = importlib.import_module(f"sections.{module_name}")
#     # Call the appropriate app function from the module
#     getattr(section_module, f"{module_name}_app")()
# except Exception as e:
#     st.error(f"Failed to load the {selected_section} section.")
#     st.exception(e)


import streamlit as st
import os
import importlib

# ---------------- Page Configuration ----------------
st.set_page_config(page_title="Telugu Community App", layout="wide")

# ---------------- Section Mapping ----------------
SECTIONS = {
    "Stories Sharing": "stories_sharing",
    "Proverb and Entertainment": "proverb_entertainment",
    "Desi Meme Creator": "desi_meme_creator",
    "Cooking and Recipe": "cooking_recipe",
    "Landmarks and Historical Places": "landmarks_and_historical_places",
}

# ---------------- Global CSS Styling ----------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFFFFF;
        color: #000000;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #1E90FF; 
    }
    .stButton>button {
        background-color: #1E90FF;
        color: white;
        border: None;
        border-radius: 6px;
        font-weight: bold;
        padding: 0.4em 1em;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- Sidebar Section Selector ----------------
st.sidebar.title("📚 Sections")
selected_section = st.sidebar.radio("Go to", list(SECTIONS.keys()))

# ---------------- Import and Run Selected Section Module ----------------
module_name = SECTIONS[selected_section]
function_name = f"{module_name}_app"

try:
    # Dynamically import the section module
    section_module = importlib.import_module(f"sections.{module_name}")

    print(section_module)
    # Try to get the expected function from the module
    section_app_function = getattr(section_module, function_name)

    print(section_app_function)
    # Call the app function
    section_app_function()

except ModuleNotFoundError:
    st.error(f"❌ Module `sections.{module_name}` not found.")
except AttributeError:
    st.error(f"❌ Function `{function_name}()` is missing in `{module_name}.py`.")
except Exception as e:
    st.error(
        f"❌ Failed to load the {selected_section} section due to an unexpected error."
    )
    st.exception(e)
