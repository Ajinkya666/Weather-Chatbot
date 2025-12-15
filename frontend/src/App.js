import React, { useState } from "react";
import axios from "axios";

function App() {
  const [message, setMessage] = useState("");
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    if (!message.trim()) return;

    setLoading(true);
    try {
      const res = await axios.post("http://localhost:8000/chat", {
        message: message,
      });
      setResponse(res.data.response);
    } catch (err) {
      setResponse("Something went wrong. Please try again.");
    }
    setLoading(false);
  };

  return (
    <div style={styles.page}>
      <div style={styles.card}>
        <h2 style={styles.title}>🌤️ Weather Chatbot</h2>
        <p style={styles.subtitle}>
          Ask about the weather in any city
        </p>

        <div style={styles.inputRow}>
          <input
            type="text"
            placeholder="What's the weather in Pune today?"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            style={styles.input}
            onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          />

          <button onClick={sendMessage} style={styles.button}>
            {loading ? "..." : "Send"}
          </button>
        </div>

        {response && (
          <div style={styles.responseBox}>
            <strong>Response</strong>
            <p style={styles.responseText}>{response}</p>
          </div>
        )}
      </div>
    </div>
  );
}

const styles = {
  page: {
    height: "100vh",
    background: "linear-gradient(135deg, #89f7fe, #66a6ff)",
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    fontFamily: "Arial, sans-serif",
  },
  card: {
    background: "#fff",
    padding: "30px",
    borderRadius: "12px",
    width: "420px",
    boxShadow: "0 10px 25px rgba(0,0,0,0.15)",
    textAlign: "center",
  },
  title: {
    marginBottom: "5px",
  },
  subtitle: {
    color: "#666",
    fontSize: "14px",
    marginBottom: "20px",
  },
  inputRow: {
    display: "flex",
    gap: "10px",
  },
  input: {
    flex: 1,
    padding: "10px",
    borderRadius: "6px",
    border: "1px solid #ccc",
    fontSize: "14px",
  },
  button: {
    padding: "10px 16px",
    background: "#4f46e5",
    color: "#fff",
    border: "none",
    borderRadius: "6px",
    cursor: "pointer",
    fontSize: "14px",
  },
  responseBox: {
    marginTop: "20px",
    background: "#f3f4f6",
    padding: "15px",
    borderRadius: "8px",
    textAlign: "left",
  },
  responseText: {
    marginTop: "5px",
    fontSize: "14px",
  },
};

export default App;
