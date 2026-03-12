import React, { useEffect, useState, useRef } from "react";
import { fetchEvents } from "../api/events";
import { useNavigate } from "react-router-dom";
import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";
import "./dashboard.css";

export default function Dashboard() {
  const [news, setNews] = useState([]);
  const [drawerOpen, setDrawerOpen] = useState(false);
  const navigate = useNavigate();
  const tableRef = useRef(null);

  /* ================= LOAD NEWS ================= */
  useEffect(() => {
    loadNews();
  }, []);

  const loadNews = async () => {
    try {
      const res = await fetchEvents();
      const sorted = [...res.data].sort((a, b) => b.id - a.id);
      setNews(sorted);
    } catch (err) {
      console.error("Error fetching news:", err);
    }
  };

  /* ================= AUTO SCROLL ================= */
  useEffect(() => {
    const container = tableRef.current;
    if (!container) return;

    let animationFrame;
    const speed = 0.6;

    const scroll = () => {
      if (container.scrollHeight > container.clientHeight) {
        container.scrollTop += speed;

        if (
          container.scrollTop >=
          container.scrollHeight - container.clientHeight
        ) {
          container.scrollTop = 0;
        }
      }

      animationFrame = requestAnimationFrame(scroll);
    };

    animationFrame = requestAnimationFrame(scroll);

    return () => cancelAnimationFrame(animationFrame);
  }, []);

  /* ================= LOGOUT ================= */
  const handleLogout = () => {
    localStorage.clear();
    navigate("/");
  };

  /* ================= DATA CALCULATIONS ================= */
  const totalNews = news.length;
  const sourceCount = [...new Set(news.map((n) => n.source))].length;

  const locationData = Object.values(
    news.reduce((acc, item) => {
      const location = item.location || "Unknown";
      if (!acc[location]) acc[location] = { name: location, value: 0 };
      acc[location].value += 1;
      return acc;
    }, {})
  );

  return (
    <div className="dashboard">
      {/* ================= SIDEBAR ================= */}
      <div className="sidebar">
        <h2
          onClick={() => setDrawerOpen(!drawerOpen)}
          className="panel-title"
        >
          📰 News Panel
        </h2>

        <div className={`drawer ${drawerOpen ? "open" : ""}`}>
          <button onClick={handleLogout} className="logout-btn">
            Logout
          </button>

          <button onClick={loadNews} className="refresh-btn">
            Refresh News
          </button>

          {/* ✅ NEW SIGNALS BUTTON */}
          <button
            onClick={() => navigate("/signals")}
            className="signals-btn"
          >
            View Intelligence Signals
          </button>
        </div>
      </div>

      {/* ================= CONTENT ================= */}
      <div className="content">
        <h1 className="main-heading">Live News Dashboard</h1>

        {/* ================= TOP CARDS + CHART ================= */}
        <div className="top-section">
          <div className="circle-container">
            <div className="circle-card blue">
              <h2>{totalNews}</h2>
              <p>Total News</p>
            </div>

            <div className="circle-card purple">
              <h2>{sourceCount}</h2>
              <p>Sources</p>
            </div>

            <div className="circle-card green">
              <h2>{locationData.length}</h2>
              <p>Locations</p>
            </div>
          </div>

          <div className="chart-container">
            <ResponsiveContainer width="100%" height={280}>
              <PieChart>
                <Pie
                  data={locationData}
                  dataKey="value"
                  nameKey="name"
                  innerRadius={70}
                  outerRadius={110}
                >
                  {locationData.map((entry, index) => (
                    <Cell
                      key={index}
                      fill={[
                        "#00c6ff",
                        "#7c3aed",
                        "#00ff94",
                        "#ff6a00",
                        "#ff0000",
                      ][index % 5]}
                    />
                  ))}
                </Pie>
                <Tooltip />
                <Legend verticalAlign="bottom" />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* ================= NEWS TABLE ================= */}
        <div className="table-scroll" ref={tableRef}>
          <table>
            <thead>
              <tr>
                <th>Title</th>
                <th>Source</th>
                <th>Date</th>
                <th>Location</th>
              </tr>
            </thead>
            <tbody>
              {news.map((item) => (
                <tr key={item.id}>
                  <td>{item.title}</td>
                  <td>{item.source}</td>
                  <td>{item.date}</td>
                  <td>{item.location}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}