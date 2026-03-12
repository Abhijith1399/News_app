import React, { useEffect, useState, useRef } from "react";
import { getSignals } from "../api/signals";
import { useNavigate } from "react-router-dom";
import "./signals.css";

export default function SignalsPage() {
  const [signals, setSignals] = useState([]);
  const [filter, setFilter] = useState("All");
  const navigate = useNavigate();
  const containerRef = useRef(null);

  const fetchData = async () => {
    const data = await getSignals();
    const sorted = [...data].sort((a, b) => b.id - a.id);
    setSignals(sorted);
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 10000); // Refresh every 10s
    return () => clearInterval(interval);
  }, []);

  const filtered =
    filter === "All"
      ? signals
      : signals.filter((item) => item.sentiment === filter);

  /* ========== AUTO SCROLL ========== */
  useEffect(() => {
    const container = containerRef.current;
    if (!container) return;

    let animationFrame;
    const speed = 0.6; // Adjust scroll speed

    const scroll = () => {
      if (container.scrollHeight > container.clientHeight) {
        container.scrollTop += speed;

        if (container.scrollTop >= container.scrollHeight - container.clientHeight) {
          container.scrollTop = 0; // Reset to top
        }
      }
      animationFrame = requestAnimationFrame(scroll);
    };

    animationFrame = requestAnimationFrame(scroll);

    return () => cancelAnimationFrame(animationFrame);
  }, [filtered]); // Re-run if filtered signals change

  return (
    <div className="signals-container">
      <div className="signals-header">
        <h2>Intelligence Signals</h2>
        <button onClick={() => navigate("/dashboard")} className="back-btn">
          Back to Dashboard
        </button>
      </div>

      <div className="filter-buttons">
        {["All", "Positive", "Neutral", "Negative"].map((type) => (
          <button
            key={type}
            className={filter === type ? "active" : ""}
            onClick={() => setFilter(type)}
          >
            {type}
          </button>
        ))}
      </div>

      {/* Signals list container with scroll */}
      <div className="signals-list-container" ref={containerRef}>
        <div className="signals-list">
          {filtered.map((signal) => (
            <div
              key={signal.id}
              className={`signal-card ${signal.sentiment.toLowerCase()}`}
            >
              <h3>{signal.title}</h3>

              <div className="meta">
                <span>{signal.category}</span>
                <span>{signal.signal_type}</span>
              </div>

              <p><strong>Reason:</strong> {signal.reason}</p>
              <p><strong>Confidence:</strong> {(signal.confidence * 100).toFixed(0)}%</p>

              <div className="sentiment">
                Sentiment: {signal.sentiment}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}