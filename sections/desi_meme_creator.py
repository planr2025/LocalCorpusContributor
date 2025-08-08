import streamlit as st
import os
import json
from PIL import Image, ImageDraw, ImageFont
import uuid

# --- Constants ---
BASE_DIR = os.path.dirname(__file__)
TEMPLATE_FOLDER = os.path.join(BASE_DIR, "templates")
DATA_FILE = os.path.join(BASE_DIR, "meme_data.json")
FONT_PATH = os.path.join(BASE_DIR, "arial.ttf")
CSS_FILE = os.path.join(BASE_DIR, "styles", "style.css")


# --- Load CSS ---
def local_css(file_path):
    if os.path.exists(file_path):
        with open(file_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    else:
        st.warning(f"⚠️ Style file not found: {file_path}")


# --- App Entry Point ---
def desi_meme_creator_app():
    # Custom Tab Styling
    st.markdown(
        """
        
        <style>
        .stTabs [data-baseweb="tab-list"] {
            display: flex;
            justify-content: space-around;
            border-radius: 12px;
            overflow: hidden;
            background-color: #f0f2f6;
            padding: 5px;
        }
        .stTabs [data-baseweb="tab"] {
            font-size: 18px;
            font-weight: 600;
            color: black;
            border-radius: 16px;
            padding: 12px 24px;
            margin: 4px;
            transition: all 0.3s ease-in-out;
        }
        .stTabs [aria-selected="true"] {
            background-color: #0066cc;
            color: white;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # --- Save Meme ---
    def save_meme(image, username, text, template_name):
        meme_id = str(uuid.uuid4())
        filename = f"meme_{meme_id}.png"
        path = os.path.join(TEMPLATE_FOLDER, filename)
        image.save(path)

        meme_entry = {
            "id": meme_id,
            "username": username,
            "text": text,
            "template": template_name,
            "image_path": filename,
            "likes": [],
            "comments": [],
        }

        meme_data.append(meme_entry)
        with open(DATA_FILE, "w") as f:
            json.dump(meme_data, f, indent=2)

    # --- Generate Meme ---
    def generate_meme(template_path, text):
        image = Image.open(template_path).convert("RGB")
        draw = ImageDraw.Draw(image)
        try:
            font = ImageFont.truetype(FONT_PATH, 30)
        except:
            font = ImageFont.load_default()

        width, height = image.size
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        x = (width - text_width) / 2
        y = height - text_height - 10
        draw.text((x, y), text, fill="white", font=font)
        return image

    # --- App Initialization ---
    # st.set_page_config(page_title="Desi Meme Creator", layout="wide")
    local_css(CSS_FILE)

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)

    try:
        with open(DATA_FILE, "r") as f:
            meme_data = json.load(f)
    except json.JSONDecodeError:
        meme_data = []

    # st.title("")
    st.markdown("<h2 style='text-align:center;'>🎭 Desi Meme Creator</h2>", unsafe_allow_html=True)
    tabs = st.tabs(["🖼️ Create Meme", "🔥 Meme Feed", "👤 My Posts"])

    # --- Tab 1: Create Meme ---
    with tabs[0]:
        st.header("🖼️ Choose a Template and Create Meme")
        section = st.radio(
            "Choose Section", ["1️⃣ Select Template", "2️⃣ Edit & Post Meme"]
        )

        if section == "1️⃣ Select Template":
            st.subheader("🎬 Available Templates")
            if not os.path.exists(TEMPLATE_FOLDER):
                st.error("❌ Template folder not found.")
            else:
                template_files = [
                    f
                    for f in os.listdir(TEMPLATE_FOLDER)
                    if f.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))
                ]
                cols = st.columns(3)
                for i, filename in enumerate(template_files):
                    img_path = os.path.join(TEMPLATE_FOLDER, filename)
                    with cols[i % 3]:
                        st.image(img_path, caption=filename, use_container_width=True)
                        if st.button("Select", key=f"select_{i}"):
                            st.session_state.selected_template = img_path
                            st.success(f"✅ Selected: {filename}")

        elif section == "2️⃣ Edit & Post Meme":
            if "selected_template" not in st.session_state:
                st.warning("⚠️ Please select a template in section 1 first.")
            else:
                st.image(
                    st.session_state.selected_template,
                    caption="Selected Template",
                    use_container_width=True,
                )
                username = st.text_input("👤 Enter your username")
                text = st.text_input("✏️ Enter meme text")

                if st.button("🚀 Post Meme"):
                    if username and text:
                        meme_img = generate_meme(
                            st.session_state.selected_template, text
                        )
                        save_meme(
                            meme_img,
                            username,
                            text,
                            os.path.basename(st.session_state.selected_template),
                        )
                        st.success("✅ Meme posted successfully!")
                        del st.session_state.selected_template
                        st.rerun()
                    else:
                        st.error("⚠️ Please fill in both username and text.")

    # --- Tab 2: Meme Feed ---

    with tabs[1]:
        st.header("🔥 Meme Feed")
        if meme_data:
            for i in range(0, len(meme_data), 3):
                cols = st.columns(3)
                for j in range(3):
                    if i + j < len(meme_data):
                        meme = meme_data[i + j]
                        with cols[j]:
                            st.image(
                                os.path.join(TEMPLATE_FOLDER, meme["image_path"]),
                                caption=f"By @{meme['username']}",
                                use_container_width=True,
                            )
                            if st.button(
                                f"👍 Like ({len(meme['likes'])})",
                                key=f"like_{meme['id']}",
                            ):
                                user_id = st.session_state.get(
                                    "user_id", meme["username"]
                                )
                                if user_id not in meme["likes"]:
                                    meme["likes"].append(user_id)
                                    with open(DATA_FILE, "w") as f:
                                        json.dump(meme_data, f, indent=2)
                                    st.rerun()

                            comment = st.text_input(
                                "💬 Comment", key=f"comment_{meme['id']}"
                            )
                            if st.button("Post", key=f"post_comment_{meme['id']}"):
                                if comment:
                                    meme["comments"].append(comment)
                                    with open(DATA_FILE, "w") as f:
                                        json.dump(meme_data, f, indent=2)
                                    st.rerun()

                            if meme["comments"]:
                                for c in meme["comments"]:
                                    st.markdown(f"🗨️ {c}")
        else:
            st.info("No memes yet. Be the first to post!")

    # --- Tab 3: My Posts ---
    with tabs[2]:
        st.header("👤 My Posted Memes")
        my_username = st.text_input(
            "Enter your username to view your memes", key="my_username"
        )
        if my_username:
            my_memes = [m for m in meme_data if m["username"] == my_username]
            if my_memes:
                cols = st.columns(3)
                for i, meme in enumerate(my_memes):
                    with cols[i % 3]:
                        st.image(
                            os.path.join(TEMPLATE_FOLDER, meme["image_path"]),
                            caption=f"{meme['text']}",
                            use_container_width=True,
                        )
            else:
                st.warning("No posts found for this user.")
