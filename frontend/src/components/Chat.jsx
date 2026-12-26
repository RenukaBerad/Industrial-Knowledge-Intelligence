import { useState } from "react";
import { sendChatMessage } from "../services/documentService";

function Chat() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  // Handle sending questions
  const handleSend = async () => {
    if (!question.trim()) {
      return;
    }

    const userMessage = {
      role: "user",
      content: question,
    };

    setMessages((previous) => [...previous, userMessage]);
    setQuestion("");

    try {
      setLoading(true);

      const response = await sendChatMessage(question);

      const aiMessage = {
        role: "assistant",
        content: response.data.answer,
        sources: response.data.sources,
      };

      setMessages((previous) => [...previous, aiMessage]);
    } catch (error) {
      console.error("Chat error:", error);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content:
            error.response?.data?.detail ||
            "Something went wrong. Please try again.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-container">
      <div className="chat-header">
        <div>
          <h2>AI Assistant</h2>
          <p>Ask questions about your uploaded industrial documents.</p>
        </div>

        <button
          className="clear-chat-button"
          onClick={() => setMessages([])}
          disabled={messages.length === 0 || loading}
        >
          Clear Conversation
        </button>
      </div>

      <div className="chat-messages">
        {messages.map((message, index) => (
          <div key={index} className={`message ${message.role}`}>
            <strong>{message.role === "user" ? "You" : "AI Assistant"}</strong>

            <p>{message.content}</p>

            {message.sources && message.sources.length > 0 && (
              <div className="sources">
                <strong>Sources:</strong>
                {message.sources.map((source, sourceIndex) => (
                  <p key={sourceIndex}>
                    {source.document} — Page {source.page}
                  </p>
                ))}
              </div>
            )}
          </div>
        ))}

        {loading && (
          <div className="typing-indicator">
            <span></span>
            <span></span>
            <span></span>
            <p>AI Assistant is thinking...</p>
          </div>
        )}
      </div>

      <div className="chat-input">
        <input
          type="text"
          placeholder="Ask a question about your documents..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") {
              handleSend();
            }
          }}
        />

        <button onClick={handleSend} disabled={loading}>
          {loading ? "Sending..." : "Send"}
        </button>
      </div>
    </div>
  );
}

export default Chat;
