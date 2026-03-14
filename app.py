import streamlit as st
import pandas as pd

from database import init_db, add_knowledge, fetch_all_knowledge, delete_knowledge
from assistant import search_knowledge

st.set_page_config(page_title="Personal AI Knowledge Assistant", layout="wide")

init_db()

st.title("Personal AI Knowledge Assistant")
st.write("Store personal knowledge, notes, and ask questions from your own knowledge base.")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Knowledge", "Ask Assistant", "View Knowledge Base", "Delete Knowledge"]
)

if menu == "Add Knowledge":
    st.subheader("Add New Knowledge")

    title = st.text_input("Title")
    category = st.text_input("Category")
    content = st.text_area("Content / Notes", height=200)

    if st.button("Save Knowledge"):
        if title.strip() and content.strip():
            add_knowledge(title.strip(), content.strip(), category.strip())
            st.success("Knowledge saved successfully.")
        else:
            st.error("Title and content are required.")

elif menu == "Ask Assistant":
    st.subheader("Ask a Question")

    query = st.text_input("Enter your question")
    knowledge_rows = fetch_all_knowledge()

    if st.button("Ask"):
        if not knowledge_rows:
            st.warning("No knowledge found. Please add knowledge first.")
        elif not query.strip():
            st.error("Please enter a question.")
        else:
            best_match, top_matches = search_knowledge(query.strip(), knowledge_rows)

            if best_match:
                best_note, best_score = best_match

                st.markdown("## Best Answer")
                st.write(f"**Title:** {best_note['title']}")
                st.write(f"**Category:** {best_note['category']}")
                st.write(f"**Content:** {best_note['content']}")
                st.write(f"**Similarity Score:** {round(float(best_score) * 100, 2)}%")

                st.markdown("## Top Matching Knowledge")
                for item, score in top_matches:
                    with st.expander(f"{item['title']} ({round(float(score) * 100, 2)}%)"):
                        st.write(f"**Category:** {item['category']}")
                        st.write(item['content'])
            else:
                st.info("No relevant knowledge found.")

elif menu == "View Knowledge Base":
    st.subheader("Knowledge Base")

    rows = fetch_all_knowledge()

    if rows:
        df = pd.DataFrame(rows, columns=["ID", "Title", "Content", "Category", "Created At"])
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No knowledge available.")

elif menu == "Delete Knowledge":
    st.subheader("Delete Knowledge Entry")

    rows = fetch_all_knowledge()

    if rows:
        options = {f"{row[0]} - {row[1]}": row[0] for row in rows}
        selected = st.selectbox("Select Note to Delete", list(options.keys()))

        if st.button("Delete Selected Note"):
            delete_knowledge(options[selected])
            st.success("Knowledge deleted successfully.")
            st.rerun()
    else:
        st.info("No knowledge available to delete.")