import streamlit as st
from graph import app
from food_detector import detect_foods
from image_fetcher import get_food_image
from nodes import normal_chat

st.set_page_config(
    page_title="AI Support Agent",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SIDEBAR ---------------- #

with st.sidebar:

    st.title("🤖 AI Support Agent")

    st.markdown("### System Status")
    st.success("Agent Online")

    st.markdown("---")

    st.markdown("### Features")

    st.markdown("""
    - LangGraph Workflow
    - Human-in-the-loop
    - Sensitive Detection
    - Groq LLM
    - Dynamic Food Images
    """)

    st.markdown("---")

    st.markdown("### Alerts")

    if "pending_sensitive_query" in st.session_state and st.session_state.pending_sensitive_query:
        st.warning("Sensitive request pending!")
    else:
        st.info("No pending approvals")


# ---------------- SESSION STATE ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_sensitive_query" not in st.session_state:
    st.session_state.pending_sensitive_query = None


# ---------------- MAIN PAGE ---------------- #

st.title("💬 Customer Support Chat")

st.caption(
    "AI-powered customer support with human approval workflow"
)


# ---------------- CHAT HISTORY ---------------- #

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        # Show images for assistant responses
        if message["role"] == "assistant":

            foods = detect_foods(message["content"])

            if foods:

                st.markdown("### 🍽️ Menu Items")

                cols = st.columns(3)

                for index, food in enumerate(foods):

                    image_url = get_food_image(food)

                    with cols[index % 3]:

                        if image_url:

                            st.image(
                                image_url,
                                use_container_width=True
                            )

                        st.caption(food.title())


# ---------------- USER INPUT ---------------- #

query = st.chat_input("Type your message...")


if query:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.markdown(query)

    # Run LangGraph
    result = app.invoke({
        "query": query
    })

    response = result["response"]

    # ---------------- SENSITIVE FLOW ---------------- #

    if result["category"] == "sensitive":

        st.session_state.pending_sensitive_query = query

        with st.chat_message("assistant"):

            st.warning(response)

    # ---------------- NORMAL FLOW ---------------- #

    else:

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        with st.chat_message("assistant"):

            st.markdown(response)

            # Detect foods automatically
            foods = detect_foods(response)

            if foods:

                st.markdown("### 🍽️ Menu Items")

                cols = st.columns(3)

                for index, food in enumerate(foods):

                    image_url = get_food_image(food)

                    with cols[index % 3]:

                        if image_url:

                            st.image(
                                image_url,
                                use_container_width=True
                            )

                        st.caption(food.title())


# ---------------- HUMAN APPROVAL PANEL ---------------- #

if st.session_state.pending_sensitive_query:

    st.divider()

    st.subheader("🔒 Human Approval Panel")

    st.error(
        f"Sensitive Query Detected:\n\n"
        f"{st.session_state.pending_sensitive_query}"
    )

    col1, col2 = st.columns(2)

    # ---------------- APPROVE ---------------- #

    with col1:

        if st.button(
            "✅ Approve",
            use_container_width=True
        ):

            approved_response = normal_chat({
                "query": st.session_state.pending_sensitive_query
            })

            response_text = approved_response["response"]

            st.session_state.messages.append({
                "role": "assistant",
                "content": response_text
            })

            st.session_state.pending_sensitive_query = None

            st.rerun()

    # ---------------- REJECT ---------------- #

    with col2:

        if st.button(
            "❌ Reject",
            use_container_width=True
        ):

            st.session_state.messages.append({
                "role": "assistant",
                "content": "Sensitive request rejected by human."
            })

            st.session_state.pending_sensitive_query = None

            st.rerun()