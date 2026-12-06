import { useEffect, useState } from "react";
import "./App.css";

type BackendData = {
  project: string;
  status: string;
  message: string;
};

function App() {
  const [data, setData] = useState<BackendData | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/")
      .then((res) => res.json())
      .then((json) => setData(json))
      .catch(() => setError("Backend se connect nahi ho pa raha hai"));
  }, []);

  return (
    <div style={{ fontFamily: "Arial", padding: "40px" }}>
      <h1>MECHNOVA AI</h1>
      <p>Intelligent Engineering. Faster Innovation.</p>

      <hr />

      {error && <p style={{ color: "red" }}>{error}</p>}

      {data ? (
        <div>
          <p><b>Project:</b> {data.project}</p>
          <p><b>Status:</b> {data.status}</p>
          <p><b>Message:</b> {data.message}</p>
        </div>
      ) : (
        !error && <p>Backend se data aa raha hai...</p>
      )}
    </div>
  );
}

export default App;