# Python MongoDB LlamaIndex RAG

A CLI-based RAG (Retrieval-Augmented Generation) application that loads data from MongoDB, indexes it using LlamaIndex, and allows users to ask natural language questions about the data.

## Features

- **MongoDB Integration**: Fetches document data directly from a MongoDB collection.
- **LlamaIndex**: Uses VectorStoreIndex for efficient retrieval and context-aware answering.
- **OpenAI GPT-4o-mini**: Powered by OpenAI's latest efficient model for high-quality responses.
- **Interactive CLI**: Simple loop to ask questions continuously.

## Prerequisites

- Python 3.8+
- MongoDB instance (local or Atlas) containing the target data.
- OpenAI API Key.

## Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd <project-directory>
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**:
   Create a `.env` file in the root directory with the following variables:

   ```env
   OPENAI_API_KEY=sk-proj-...
   MONGO_URI=mongodb+srv://<user>:<password>@<cluster>.mongodb.net/?retryWrites=true&w=majority
   MONGO_DB=your_db_name
   MONGO_COLLECTION=your_collection_name
   ```

## Usage

1. **Run the application**:
   ```bash
   python app.py
   ```

2. **Interact**:
   - The app will load documents from MongoDB (filtering by `runner="Saint Zac"` by default, configurable in code).
   - Once the index is built, you will see a prompt: `Ask a question (or type 'exit'):`.
   - Type your question and press Enter.

   ![Command Output](command_output.png)

## Code Structure

- `app.py`: Main entry point. Handles MongoDB connection, data loading, indexing, and the interactive query loop.
