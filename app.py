import streamlit as st
from google import genai

from modules.prompt_engineering import (
    zero_shot_prompt,
    few_shot_prompt,
    role_based_prompt,
    structured_prompt
)

from modules.document_chat import (
    extract_pdf_text,
    split_text,
    create_vector_database,
    retrieve_relevant_chunks,
    prepare_document_context
)

from modules.agent import StudyAssistantAgent


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="GenAI Smart Study Assistant",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# GEMINI API CONNECTION
# ==========================================

try:
    api_key = st.secrets["GEMINI_API_KEY"]

    client = genai.Client(
        api_key=api_key
    )

    MODEL_NAME = "gemini-3.5-flash-lite"

except Exception:
    st.error(
        "Gemini API key not found. "
        "Please check your .streamlit/secrets.toml file."
    )
    st.stop()


# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_chunks" not in st.session_state:
    st.session_state.document_chunks = []

if "vector_index" not in st.session_state:
    st.session_state.vector_index = None

if "document_name" not in st.session_state:
    st.session_state.document_name = ""

if "agent_results" not in st.session_state:
    st.session_state.agent_results = []


# ==========================================
# APPLICATION TITLE
# ==========================================

st.title("🎓 GenAI Smart Study Assistant")

st.write(
    "Your intelligent learning companion powered by "
    "Generative AI, Prompt Engineering, RAG and AI Agents."
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("⚙️ Settings")

app_mode = st.sidebar.selectbox(
    "Choose Application Mode",
    [
        "💬 Study Chat",
        "📚 Document Q&A",
        "🤖 AI Agent"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("📚 Upload Study Material")

uploaded_file = st.sidebar.file_uploader(
    "Upload a PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.sidebar.button("Process Document"):

        try:
            with st.spinner("Processing your PDF..."):

                extracted_text = extract_pdf_text(
                    uploaded_file
                )

                if not extracted_text.strip():
                    st.sidebar.error(
                        "No readable text found in this PDF."
                    )

                else:
                    chunks = split_text(
                        extracted_text
                    )

                    vector_index, embeddings = (
                        create_vector_database(chunks)
                    )

                    st.session_state.document_chunks = chunks

                    st.session_state.vector_index = vector_index

                    st.session_state.document_name = (
                        uploaded_file.name
                    )

                    st.sidebar.success(
                        "Document processed successfully!"
                    )

        except Exception as error:

            st.sidebar.error(
                f"Document processing failed: {error}"
            )


if st.session_state.vector_index is not None:

    st.sidebar.success(
        f"📄 Loaded: {st.session_state.document_name}"
    )

else:

    st.sidebar.info(
        "Upload a PDF to activate document-based learning."
    )


st.sidebar.divider()

if st.sidebar.button("🗑️ Clear Chat History"):

    st.session_state.messages = []

    st.session_state.agent_results = []

    st.rerun()


# ==========================================
# STUDY CHAT MODE
# ==========================================

if app_mode == "💬 Study Chat":

    st.header("💬 AI Study Chat")

    st.write(
        "Ask questions and learn concepts using different "
        "prompt engineering techniques."
    )

    prompt_type = st.selectbox(
        "Choose Prompt Engineering Technique",
        [
            "Zero-shot Prompting",
            "Few-shot Prompting",
            "Role-based Prompting",
            "Structured Output"
        ]
    )

    st.divider()

    # Display previous messages

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask your study question here..."
    )

    if user_question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_question
            }
        )

        with st.chat_message("user"):

            st.markdown(user_question)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:

                    # Select prompt technique

                    if prompt_type == "Zero-shot Prompting":

                        prompt = zero_shot_prompt(
                            user_question
                        )

                    elif prompt_type == "Few-shot Prompting":

                        prompt = few_shot_prompt(
                            user_question
                        )

                    elif prompt_type == "Role-based Prompting":

                        prompt = role_based_prompt(
                            user_question
                        )

                    else:

                        prompt = structured_prompt(
                            user_question
                        )

                    # Add document context when available

                    if st.session_state.vector_index is not None:

                        relevant_chunks = (
                            retrieve_relevant_chunks(
                                user_question,
                                st.session_state.document_chunks,
                                st.session_state.vector_index,
                                top_k=3
                            )
                        )

                        document_context = (
                            prepare_document_context(
                                relevant_chunks
                            )
                        )

                        prompt = f"""
                        You are a helpful study assistant.

                        Use the following document context
                        to answer the student's question.

                        DOCUMENT CONTEXT:
                        {document_context}

                        STUDENT QUESTION:
                        {user_question}

                        IMPORTANT:
                        - Prioritize the document context.
                        - Do not invent information.
                        - If the answer is not in the document,
                          clearly mention that.
                        - Explain in simple English.
                        """

                    # Add conversation history

                    conversation_history = ""

                    for message in st.session_state.messages[-6:]:

                        conversation_history += (
                            f"{message['role']}: "
                            f"{message['content']}\n"
                        )

                    final_prompt = f"""
                    Previous Conversation:

                    {conversation_history}

                    Current Question:

                    {prompt}

                    Answer clearly and accurately.
                    """

                    response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=final_prompt
                    )

                    answer = response.text

                    st.markdown(answer)

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer
                        }
                    )

                except Exception as error:

                    st.error(
                        f"Something went wrong: {error}"
                    )


# ==========================================
# DOCUMENT Q&A MODE
# ==========================================

elif app_mode == "📚 Document Q&A":

    st.header("📚 Chat With Your Documents")

    st.write(
        "Upload a PDF through the sidebar and ask "
        "questions based on its content."
    )

    if st.session_state.vector_index is None:

        st.info(
            "Please upload and process a PDF using the sidebar."
        )

    else:

        st.success(
            f"Document ready: {st.session_state.document_name}"
        )

        st.divider()

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        document_question = st.chat_input(
            "Ask something about your document..."
        )

        if document_question:

            st.session_state.messages.append(
                {
                    "role": "user",
                    "content": document_question
                }
            )

            with st.chat_message("user"):

                st.markdown(document_question)

            with st.chat_message("assistant"):

                with st.spinner("Searching document..."):

                    try:

                        relevant_chunks = (
                            retrieve_relevant_chunks(
                                document_question,
                                st.session_state.document_chunks,
                                st.session_state.vector_index,
                                top_k=3
                            )
                        )

                        context = prepare_document_context(
                            relevant_chunks
                        )

                        rag_prompt = f"""
                        You are a document-based AI assistant.

                        Answer the question using the context below.

                        DOCUMENT CONTEXT:
                        {context}

                        QUESTION:
                        {document_question}

                        INSTRUCTIONS:
                        1. Use the provided document context.
                        2. Do not invent facts.
                        3. If the answer is unavailable,
                           clearly say so.
                        4. Explain in simple English.
                        """

                        response = client.models.generate_content(
                            model=MODEL_NAME,
                            contents=rag_prompt
                        )

                        answer = response.text

                        st.markdown(answer)

                        st.session_state.messages.append(
                            {
                                "role": "assistant",
                                "content": answer
                            }
                        )

                    except Exception as error:

                        st.error(
                            f"Document Q&A error: {error}"
                        )


# ==========================================
# AI AGENT MODE
# ==========================================

elif app_mode == "🤖 AI Agent":

    st.header("🤖 Intelligent AI Agent")

    st.write(
        "The AI Agent understands your task, selects "
        "an appropriate tool and executes it."
    )

    st.info(
        "Available tools: Calculator, Text Summarizer "
        "and Text Analyzer."
    )

    st.divider()

    agent_task = st.text_area(
        "Enter your task",
        placeholder=(
            "Examples:\n"
            "Calculate 25 * 40\n"
            "Analyze this text: Artificial Intelligence is growing.\n"
            "Summarize this text: [Paste your text]"
        ),
        height=150
    )

    if st.button("🚀 Run AI Agent"):

        if not agent_task.strip():

            st.warning(
                "Please enter a task first."
            )

        else:

            try:

                with st.spinner(
                    "AI Agent is analyzing your request..."
                ):

                    agent = StudyAssistantAgent(
                        client,
                        MODEL_NAME
                    )

                    result = agent.run(
                        agent_task
                    )

                    selected_action = result.get(
                        "action",
                        "unknown"
                    )

                    agent_output = result.get(
                        "result",
                        "No result returned."
                    )

                    # Normal AI response

                    if selected_action == "respond":

                        response = client.models.generate_content(
                            model=MODEL_NAME,
                            contents=agent_task
                        )

                        agent_output = response.text

                    st.session_state.agent_results.append(
                        {
                            "task": agent_task,
                            "action": selected_action,
                            "result": agent_output
                        }
                    )

                st.subheader("🧠 Agent Decision")

                st.write(
                    f"Selected Action: **{selected_action}**"
                )

                st.subheader("📌 Agent Result")

                if selected_action == "error":

                    st.error(agent_output)

                else:

                    st.success("Task completed!")

                    if isinstance(agent_output, dict):

                        st.json(agent_output)

                    else:

                        st.write(agent_output)

            except Exception as error:

                st.error(
                    f"Agent execution failed: {error}"
                )

    # Display previous agent results

    if st.session_state.agent_results:

        st.divider()

        st.subheader("📜 Previous Agent Tasks")

        for item in reversed(
            st.session_state.agent_results
        ):

            with st.expander(item["task"][:80]):

                st.write(
                    f"Action: {item['action']}"
                )

                st.write(
                    f"Result: {item['result']}"
                )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;">

    🎓 GenAI Smart Study Assistant

    <br>

    Built using Python, Streamlit, Gemini API,
    Prompt Engineering, RAG and AI Agents.

    </div>
    """,
    unsafe_allow_html=True
)