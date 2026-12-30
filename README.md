# 🎓 GenAI Smart Study Assistant

An intelligent learning application powered by Generative AI, Prompt Engineering, Retrieval-Augmented Generation (RAG), and AI Agents.

## 🚀 Project Overview

GenAI Smart Study Assistant is an AI-powered educational application designed to help students understand concepts, interact with study materials, and perform intelligent tasks.

The application integrates Google's Gemini API with multiple AI techniques to provide an interactive learning experience.

## ✨ Key Features

### 1. AI Study Chat
- Answers educational questions.
- Supports zero-shot prompting.
- Supports few-shot prompting.
- Supports role-based prompting.
- Provides structured responses.

### 2. Document Q&A using RAG
- Upload PDF study materials.
- Extract text from documents.
- Split documents into smaller chunks.
- Generate text embeddings.
- Store embeddings using FAISS.
- Retrieve relevant information.
- Generate context-based answers.

### 3. Intelligent AI Agent
- Understands user requests.
- Selects appropriate tools.
- Executes mathematical calculations.
- Analyzes text.
- Provides basic text summarization.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development |
| Streamlit | User interface |
| Google Gemini API | AI response generation |
| Sentence Transformers | Text embeddings |
| FAISS | Vector search |
| PyPDF | PDF extraction |
| NumPy | Numerical operations |

## 🏗️ System Architecture

Refer to [architecture.md](architecture.md) for the complete system architecture diagram.

## 📁 Project Structure

```text
GenAI_Smart_Study_Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── architecture.md
├── .gitignore
│
├── .streamlit/
│   └── secrets.toml
│
├── modules/
│   ├── prompt_engineering.py
│   ├── document_chat.py
│   ├── tools.py
│   └── agent.py
│
└── data/
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project

```bash
cd GenAI_Smart_Study_Assistant
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Gemini API Key

Create the following file:

```text
.streamlit/secrets.toml
```

Add your API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Never upload your private API key to GitHub.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📚 Application Modes

**Study Chat:** Ask questions and explore different prompting techniques.

**Document Q&A:** Upload PDFs and ask questions based on their content.

**AI Agent:** Submit tasks and allow the agent to select and execute available tools.

## 🔮 Future Enhancements

- Conversation memory improvements.
- More advanced AI agent capabilities.
- Support for additional document formats.
- Improved document retrieval.
- More educational tools.
- Enhanced user experience.

## 🎯 Project Objective

To develop an integrated Generative AI application demonstrating practical implementation of LLM APIs, Prompt Engineering, RAG, embeddings, vector databases, and AI Agents.

## 👩‍💻 Developed With

Python | Streamlit | Google Gemini | Generative AI