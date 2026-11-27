🔍 NewsLens AI

Intelligent Newsletter Analysis Using Generative AI

-------------------------------------------------------------------
  **Upload Documents • Ask Questions • Get Intelligent Answers**
-------------------------------------------------------------------
📌 About the Project


NewsLens AI is an AI-powered document question-answering application designed to make information discovery faster and easier.

It allows users to upload newsletter PDFs, ask questions based on their content, retrieve relevant evidence, and receive clear, easy-to-understand answers using Google Gemini AI.

Instead of manually going through lengthy documents, users can simply upload, ask, and understand.

-------------------------------------------------------------------

✨ Key Features

Feature| Description
📄 PDF Upload| Upload newsletter and document PDFs
🔎 Evidence Retrieval| Extract relevant information based on the user's question
🤖 AI-Generated Answers| Generate clear answers using Google Gemini
⚡ Quick Information Access| Find useful information without manually reading the entire document
🎨 User-Friendly Interface| Simple and easy-to-use web application

---------------------------------------------------------------------

🏗️ System Architecture

NewsLens AI follows a document-processing and question-answering workflow.

       ┌─────────────────────┐
       │    PDF Upload       │
       └──────────┬──────────┘
                  │
                  ▼
       ┌─────────────────────┐
       │  PDF Text Extraction│
       │     (PyMuPDF)       │
       └──────────┬──────────┘
                  │
                  ▼
       ┌─────────────────────┐
       │   Text Processing   │
       │   and Chunking      │
       └──────────┬──────────┘
                  │
                  ▼
       ┌─────────────────────┐
       │  Evidence Retrieval │
       └──────────┬──────────┘
                  │
          User's Question
                  │
                  ▼
       ┌─────────────────────┐
       │   Google Gemini AI  │
       └──────────┬──────────┘
                  │
                  ▼
       ┌─────────────────────┐
       │  AI-Generated Answer│
       └─────────────────────┘

--------------------------------------------------------------------

🛠️ Technology Stack

Technology| Usage
Python| Backend development
Flask| Web application framework
HTML5| Frontend structure
CSS3| Styling and interface design
JavaScript| Frontend interactions
PyMuPDF| PDF text extraction
Google Gemini API| AI-powered answer generation
Git & GitHub| Version control and project hosting

---------------------------------------------------------------------

📂 Project Structure

NewsLens-AI/
│
├── app.py
│   └── Flask backend and application logic
│
├── templates/
│   └── index.html
│       └── User interface
│
├── requirements.txt
│   └── Project dependencies
│
├── .gitignore
│   └── Files excluded from Git
│
└── README.md
    └── Project documentation

Note: The ".env" file is created locally to store the Gemini API key and is intentionally excluded from GitHub.

------------------------------------------------------------------------
⚙️ Installation & Setup

Follow these steps to run NewsLens AI on your local machine.

1. Clone the Repository

git clone https://github.com/Tanya21explo/NewsLens-AI.git

cd NewsLens-AI

2. Create a Virtual Environment

python -m venv venv

3. Activate the Virtual Environment

Windows PowerShell:

venv\Scripts\activate

4. Install Required Dependencies

pip install -r requirements.txt

5. Configure the Gemini API Key

Create a ".env" file in the project root directory.

Add your API key:

GEMINI_API_KEY=your_gemini_api_key

Get your API key from "Google AI Studio" (https://aistudio.google.com/).

Security: Never share or upload your actual API key to GitHub.

6. Run the Application

python app.py
--------------------------------------------------------------------------

🔄 Application Workflow

1. Upload: Select and upload a PDF newsletter.
2. Ask: Enter a question related to the uploaded document.
3. Retrieve: The application searches for relevant evidence from the extracted PDF content.
4. Generate: Google Gemini uses the retrieved evidence to generate an answer.
5. Understand: Read the answer in simple and understandable language.

--------------------------------------------------------------------------

🔌 API Endpoints

Endpoint| Method| Function
"/"| GET| Displays the application
"/upload"| POST| Uploads and extracts PDF content
"/ask"| POST| Retrieves relevant evidence
"/generate-answer"| POST| Generates an AI-powered answer

---------------------------------------------------------------------------

🎯 Project Objective

The primary objective of NewsLens AI is to simplify document understanding through the combination of document retrieval and generative artificial intelligence.

It aims to reduce the effort required to search lengthy newsletters and make important information more accessible.

----------------------------------------------------------------------------

🚀 Future Enhancements

- Support for additional document formats.
- Improved document retrieval accuracy.
- Conversation history for previous questions.
- Enhanced document analysis capabilities.
- More advanced user interface features.

---------------------------------------------------------------------------


Making document understanding smarter, faster and simpler.

Built with using Python, Flask and Google Gemini AI.
