🔍 NewsLens AI

NewsLens AI is an AI-powered newsletter analysis and document question-answering application. Users upload a PDF newsletter, ask questions related to its content, retrieve relevant evidence from the document, and receive simple, context-based answers generated using Google Gemini AI.

📐 Architecture

PDF Document Upload
    -> PDF Text Extraction (PyMuPDF)
    -> Text Processing and Chunking
    -> Relevant Evidence Retrieval
    -> User Question Processing
    -> Google Gemini AI Generation
    -> AI-Generated Answer

📁 Project Structure

NewsLens-AI/
|
|-- app.py                  # Flask backend and application logic
|
|-- templates/
|   |
|   |-- index.html          # Frontend user interface
|
|-- requirements.txt        # Python dependencies
|
|-- .gitignore              # Files excluded from Git
|
|-- README.md               # Project documentation
|
|-- .env                    # API key configuration (not uploaded)

⚙️ Setup Instructions

1. 🔐 Environment Variables

-> Create a ".env" file in the project root directory and configure your Google Gemini API key.

-> GEMINI_API_KEY=your-gemini-api-key

-> Important: Keep your API key private. Never upload your ".env" file to GitHub.

2. 🐍 Python Backend Setup

-> Create a virtual environment:

-> python -m venv venv

-> Activate the virtual environment on Windows:

-> venv\Scripts\activate

-> Install the required dependencies:

-> pip install -r requirements.txt

3. ▶️ Run the Application

-> Start the Flask application:

-> python app.py


🔄 Application Workflow

1. Document Upload – Users upload a PDF newsletter.
2. Text Extraction – PyMuPDF extracts text from the uploaded PDF.
3. Evidence Retrieval – The application identifies relevant content based on the user's question.
4. AI Processing – The retrieved evidence and question are sent to Google Gemini AI.
5. Answer Generation – The application displays a clear, easy-to-understand AI-generated answer.

🔌 API Endpoints

- "GET /" – Loads the NewsLens AI web application.
- "POST /upload" – Accepts a PDF document and extracts its text content.
- "POST /ask" – Retrieves relevant evidence based on the user's question.
- "POST /generate-answer" – Generates an answer using Google Gemini AI based on the retrieved evidence.

🛠️ Technologies Used

- Python – Backend programming language.
- Flask – Web application framework.
- HTML5 – Frontend structure.
- CSS3 – User interface styling.
- JavaScript – Frontend interactions.
- PyMuPDF – PDF text extraction.
- Google Gemini API – AI-powered answer generation.
- Git & GitHub – Version control and project hosting.

🎯 Project Objective

The objective of NewsLens AI is to simplify the process of understanding lengthy newsletters and PDF documents. By combining document-based evidence retrieval with generative AI, the application helps users find relevant information and understand it without manually searching through entire documents.

🚀 Future Enhancements

- Support for DOCX and TXT documents.
- Improved evidence retrieval accuracy.
- Conversation history and follow-up questions.
- Enhanced document analysis features.
- Improved user interface and experience.

---

🔍 NewsLens AI

Making document understanding simpler with Artificial Intelligence.