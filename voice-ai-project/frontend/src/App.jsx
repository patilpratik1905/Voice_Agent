import { useState, useRef } from "react";
import "./App.css";

const API_URL = "http://localhost:5000";

export default function App() {
  const [mode, setMode] = useState("text"); // "text" | "voice"
  const [textInput, setTextInput] = useState("");
  const [transcript, setTranscript] = useState("");
  const [response, setResponse] = useState("");
  const [audioUrl, setAudioUrl] = useState(null);
  const [status, setStatus] = useState("idle"); // "idle" | "recording" | "processing"

  const mediaRecorderRef = useRef(null);
  const chunksRef = useRef([]);

  // --- Text submit ---
  async function handleTextSubmit(e) {
    e.preventDefault();
    if (!textInput.trim()) return;
    setStatus("processing");
    setTranscript(textInput);
    setResponse("");
    setAudioUrl(null);

    try {
      const res = await fetch(`${API_URL}/process`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: textInput }),
      });
      const data = await res.json();
      setResponse(data.reply);
      setAudioUrl(`${API_URL}/audio?t=${Date.now()}`);
    } catch (err) {
      setResponse("Error connecting to backend.");
    } finally {
      setStatus("idle");
    }
  }

  // --- Voice recording ---
  async function startRecording() {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    chunksRef.current = [];
    const recorder = new MediaRecorder(stream);
    mediaRecorderRef.current = recorder;

    recorder.ondataavailable = (e) => chunksRef.current.push(e.data);
    recorder.onstop = async () => {
      const blob = new Blob(chunksRef.current, { type: "audio/wav" });
      await sendAudio(blob);
      stream.getTracks().forEach((t) => t.stop());
    };

    recorder.start();
    setStatus("recording");
  }

  function stopRecording() {
    mediaRecorderRef.current?.stop();
    setStatus("processing");
  }

  async function sendAudio(blob) {
    setTranscript("");
    setResponse("");
    setAudioUrl(null);

    const formData = new FormData();
    formData.append("audio", blob, "recorded.wav");

    try {
      const res = await fetch(`${API_URL}/process`, {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      setTranscript(data.transcript || "");
      setResponse(data.reply || "");
      setAudioUrl(`${API_URL}/audio?t=${Date.now()}`);
    } catch (err) {
      setResponse("Error connecting to backend.");
    } finally {
      setStatus("idle");
    }
  }

  return (
    <div className="container">
      <h1>🎤 Voice AI</h1>

      {/* Mode toggle */}
      <div className="toggle">
        <button className={mode === "text" ? "active" : ""} onClick={() => setMode("text")}>
          Text
        </button>
        <button className={mode === "voice" ? "active" : ""} onClick={() => setMode("voice")}>
          Voice
        </button>
      </div>

      {/* Text mode */}
      {mode === "text" && (
        <form onSubmit={handleTextSubmit} className="input-row">
          <input
            type="text"
            placeholder="Type your message..."
            value={textInput}
            onChange={(e) => setTextInput(e.target.value)}
            disabled={status === "processing"}
          />
          <button type="submit" disabled={status === "processing"}>
            {status === "processing" ? "..." : "Send"}
          </button>
        </form>
      )}

      {/* Voice mode */}
      {mode === "voice" && (
        <div className="voice-controls">
          {status === "idle" && (
            <button className="record-btn" onClick={startRecording}>
              🎙 Start Recording
            </button>
          )}
          {status === "recording" && (
            <button className="record-btn recording" onClick={stopRecording}>
              ⏹ Stop Recording
            </button>
          )}
          {status === "processing" && <p className="status">Processing...</p>}
        </div>
      )}

      {/* Output */}
      {transcript && (
        <div className="card">
          <span className="label">You said</span>
          <p>{transcript}</p>
        </div>
      )}

      {response && (
        <div className="card response">
          <span className="label">AI Response</span>
          <p>{response}</p>
        </div>
      )}

      {audioUrl && (
        <div className="card">
          <span className="label">Audio</span>
          <audio controls autoPlay src={audioUrl} />
        </div>
      )}
    </div>
  );
}
