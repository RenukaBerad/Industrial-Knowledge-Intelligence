import "./App.css";
import { useState, useEffect } from "react";
import {
  getDocuments,
  uploadDocument,
  deleteDocument,
} from "./services/documentService";
import Chat from "./components/Chat";
import "./App.css";
function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [documents, setDocuments] = useState([]);
  const fetchDocuments = async () => {
    try {
      const response = await getDocuments();
      setDocuments(response.data.documents);
    } catch (error) {
      console.error("Error fetching documents:", error);
    }
  };
  useEffect(() => {
    fetchDocuments();
  }, []);
  const handleUpload = async () => {
    if (!selectedFile) {
      setMessage("Please select a PDF file first.");
      return;
    }

    try {
      setLoading(true);
      setMessage("");

      const response = await uploadDocument(selectedFile);

      setMessage(response.data.message);
      setSelectedFile(null);
      await fetchDocuments();
    } catch (error) {
      setMessage(
        error.response?.data?.detail || "Upload failed. Please try again.",
      );
    } finally {
      setLoading(false);
    }
  };
  const handleDelete = async (documentName) => {
    const confirmDelete = window.confirm(
      `Are you sure you want to delete ${documentName}?`,
    );

    if (!confirmDelete) {
      return;
    }

    try {
      await deleteDocument(documentName);

      setMessage("Document deleted successfully!");

      await fetchDocuments();
    } catch (error) {
      setMessage(error.response?.data?.detail || "Failed to delete document.");
    }
  };
  return (
    <div className="app-container">
      {/* Sidebar */}
      <aside className="sidebar">
        <h2>IKI</h2>
        <p>Industrial Knowledge Intelligence</p>

        <nav>
          <button>Dashboard</button>
          <button>Documents</button>
          <button>AI Assistant</button>
        </nav>
      </aside>

      {/* Main Workspace */}
      <main className="main-content">
        <header>
          <h1>Industrial Knowledge Intelligence</h1>
          <p>Your AI-powered industrial document assistant.</p>
        </header>

        {/* Dashboard Overview */}
        <section className="welcome-section">
          <h2>Welcome to IKI!</h2>
          <p>
            Upload your industrial documents and get instant answers using AI.
          </p>

          <div className="document-count">
            <div className="count-number">{documents.length}</div>
            <div className="count-label">Total Documents Uploaded</div>
          </div>
        </section>

        {/* Document Management */}
        <div className="dashboard-layout">
          <section className="upload-section">
            <h2>Upload Documents</h2>
            <p>Upload your industrial PDF documents to get started.</p>

            <div className="upload-box">
              <div className="upload-icon">📄</div>

              <h3>Select your PDF document</h3>

              <p>Choose an industrial manual, SOP or technical document.</p>

              <input
                type="file"
                accept=".pdf,application/pdf"
                onChange={(e) => setSelectedFile(e.target.files[0])}
              />

              {selectedFile && (
                <div className="selected-file">
                  <span>📎 {selectedFile.name}</span>
                </div>
              )}

              <p className="file-support">PDF files only</p>
            </div>
            <button
              className="upload-button"
              onClick={handleUpload}
              disabled={loading}
            >
              {loading ? "Uploading..." : "Upload Document"}
            </button>

            {message && (
              <p
                className={`status-message ${
                  message.toLowerCase().includes("success") ||
                  message.toLowerCase().includes("indexed")
                    ? "success"
                    : "error"
                }`}
              >
                {message}
              </p>
            )}
          </section>

          <section className="documents-section">
            <h2>Uploaded Documents</h2>

            {documents.length === 0 ? (
              <p>No documents uploaded yet.</p>
            ) : (
              <ul>
                {documents.map((doc, index) => (
                  <li key={index}>
                    <span>{doc.filename}</span>
                    <button onClick={() => handleDelete(doc.filename)}>
                      Delete
                    </button>
                  </li>
                ))}
              </ul>
            )}
          </section>
        </div>

        {/* AI Assistant */}
        <section className="assistant-section">
          <Chat />
        </section>
      </main>
    </div>
  );
}

export default App;
