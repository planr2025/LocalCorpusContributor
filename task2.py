import streamlit as st
from PIL import Image
import os
import uuid
import json

# Directory to store all posts
DATA_DIR = "posts"
os.makedirs(DATA_DIR, exist_ok=True)

# Post structure
SECTIONS = {
    "Stories Sharing": {"desc": "Share a story with an image and caption.", "color": "#FF6F61"},
    "Proverb and Entertainment": {"desc": "Share and discuss Telugu proverbs.", "color": "#FFD700"},
    "Desi Meme Creator": {"desc": "Create and share memes using templates.", "color": "#32CD32"},
    "Cooking and Recipe": {"desc": "Share your favorite recipes.", "color": "#FFB6C1"},
    "Landmarks and Historical Places": {"desc": "Share and discuss historical places.", "color": "#87CEEB"}
}

def load_posts(section):
    path = os.path.join(DATA_DIR, section)
    os.makedirs(path, exist_ok=True)
    posts = []
    for post_file in os.listdir(path):
        with open(os.path.join(path, post_file), 'r') as f:
            posts.append(json.load(f))
    posts.sort(key=lambda x: x['upvotes'], reverse=True)
    return posts

def save_post(section, post):
    path = os.path.join(DATA_DIR, section)
    os.makedirs(path, exist_ok=True)
    post_id = post.get("id", str(uuid.uuid4())) + ".json"
    with open(os.path.join(path, post_id), 'w') as f:
        json.dump(post, f)

def add_dummy_posts():
    for section in SECTIONS:
        path = os.path.join(DATA_DIR, section)
        os.makedirs(path, exist_ok=True)
        if not os.listdir(path):
            for i in range(3):
                post = {
                    "id": str(uuid.uuid4()),
                    "caption": f"Sample Post {i+1} in {section}",
                    "description": f"This is a dummy post {i+1} for {section}.",
                    "author": "Demo User",
                    "image": "recipe.jpg",
                    "section": section,
                    "upvotes": (i+1) * 10,
                    "comments": [
                        {"user": "UserA", "text": "Nice!", "reply": "Thanks!"},
                        {"user": "UserB", "text": "Interesting.", "reply": "Appreciated."}
                    ]
                }
                save_post(section, post)

def display_post(post):
    try:
        st.image(post['image'], width=300)
    
        st.image(post['image'], width=300)
        st.subheader(post['caption'])
        st.write(post['description'])
        st.write(f"Upvotes: {post['upvotes']}")
        if st.button("Upvote", key=f"up_{post['id']}"):
            post['upvotes'] += 1
            save_post(post['section'], post)
        if st.button("Downvote", key=f"down_{post['id']}"):
            post['upvotes'] -= 1
            save_post(post['section'], post)
        with st.expander("Comments"):
            for comment in post['comments']:
                st.write(f"**{comment['user']}**: {comment['text']}")
                if comment['user'] == post['author']:
                    st.markdown(f"_Author reply_: {comment['reply']}")
            user = st.text_input("Name", key=f"name_{post['id']}")
            text = st.text_area("Add a comment", key=f"comm_{post['id']}")
            if st.button("Submit Comment", key=f"submit_{post['id']}"):
                post['comments'].append({"user": user, "text": text, "reply": ""})
                save_post(post['section'], post)

    except:
        st.warning("Image not found, using placeholder.")
        st.image("https://via.placeholder.com/300x200.png?text=No+Image", width=300)

def main():
    st.set_page_config(page_title="Telugu Community App", layout="wide")
    st.title("Telugu Community App")
    add_dummy_posts()

    if 'section' not in st.session_state:
        st.session_state.section = None

    # Section buttons with background transitions
    st.markdown("## Choose a Section")
    cols = st.columns(len(SECTIONS))
    for idx, (sec, val) in enumerate(SECTIONS.items()):
        with cols[idx]:
            if st.button(sec, key=sec):
                st.session_state.section = sec

    if st.session_state.section:
        section = st.session_state.section
        st.markdown(f"""
            <style>
            .stApp {{
                background-color: {SECTIONS[section]['color']};
            }}
            </style>
        """, unsafe_allow_html=True)

        st.header(section)
        st.write(SECTIONS[section]['desc'])

        # Upload Form
        with st.expander("Create a Post"):
            caption = st.text_input("Caption")
            description = st.text_area("Description")
            author = st.text_input("Author")
            image_path = "recipe.jpg"  # Default dummy image for now
            if st.button("Post"):
                if caption:
                    post = {
                        "id": str(uuid.uuid4()),
                        "caption": caption,
                        "description": description,
                        "author": author,
                        "image": image_path,
                        "section": section,
                        "upvotes": 0,
                        "comments": []
                    }
                    save_post(section, post)
                    st.success("Post uploaded successfully!")
                else:
                    st.error("Caption is required.")

        # Display Posts
        st.subheader("Top Posts")
        posts = load_posts(section)
        for post in posts:
            display_post(post)

if __name__ == "__main__":
    main()