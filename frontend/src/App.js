import { useState } from "react";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer
} from "recharts";

function App() {
  const cardStyle = {
    backgroundColor: "white",
    padding: "20px",
    borderRadius: "12px",
    boxShadow: "0 2px 8px rgba(0,0,0,0.1)",
    textAlign: "center"
  };
  const [result, setResult] = useState(null);
  const [weeklyResult, setWeeklyResult] = useState(null);
  const [driverId, setDriverId] = useState("D1");
  const [trafficLevel, setTrafficLevel] = useState("high");
  const analyticsData = [
    { day: "Mon", visits: 12 },
    { day: "Tue", visits: 18 },
    { day: "Wed", visits: 9 },
    { day: "Thu", visits: 15 },
    { day: "Fri", visits: 20 }
  ];
  const predictRoute = async () => {

    const response = await fetch(
      "http://127.0.0.1:8000/predict/daily",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          driver_id: driverId,
          date: "2026-05-24",
          traffic_level: trafficLevel,
          locations: [
            {
              store_name: "Store_A",
              latitude: 12.91,
              longitude: 77.59
            },
            {
              store_name: "Store_B",
              latitude: 12.95,
              longitude: 77.61
            },
            {
              store_name: "Store_C",
              latitude: 12.89,
              longitude: 77.65
            }
          ]
        })
      }
    );

    const data = await response.json();

    setResult(data);
  };
  const predictWeeklyRoute = async () => {

    const response = await fetch(
      "http://127.0.0.1:8000/predict/weekly",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          driver_id: driverId,
          week: "2026-W20"
        })
      }
    );

    const data = await response.json();

    setWeeklyResult(data);
  };
  return (

    <div
      style={{
        backgroundColor: "#f4f6f9",
        minHeight: "100vh",
        padding: "30px",
        fontFamily: "Arial"
      }}
    >

      <h1
        style={{
          color: "#1f2937",
          marginBottom: "20px"
        }}
      >
        AI Route Prediction Dashboard
      </h1>
      <div style={{ marginBottom: "20px" }}>

        <input
          type="text"
          placeholder="Driver ID"
          value={driverId}
          onChange={(e) => setDriverId(e.target.value)}
          style={{
            padding: "10px",
            marginRight: "10px",
            borderRadius: "6px",
            border: "1px solid gray"
          }}
        />

        <select
          value={trafficLevel}
          onChange={(e) => setTrafficLevel(e.target.value)}
          style={{
            padding: "10px",
            borderRadius: "6px"
          }}
        >
          <option value="low">Low Traffic</option>
          <option value="medium">Medium Traffic</option>
          <option value="high">High Traffic</option>
        </select>

      </div>
      <button
        onClick={predictRoute}
        style={{
          padding: "12px 20px",
          backgroundColor: "#2563eb",
          color: "white",
          border: "none",
          borderRadius: "8px",
          cursor: "pointer",
          fontSize: "16px"
        }}
      >
        Predict Route
      </button>
      <button
        onClick={predictWeeklyRoute}
        style={{
          padding: "12px 20px",
          backgroundColor: "#16a34a",
          color: "white",
          border: "none",
          borderRadius: "8px",
          cursor: "pointer",
          fontSize: "16px",
          marginLeft: "10px"
        }}
      >
        Predict Weekly Route
      </button>
      {result && (
        <>
        <div
          style={{
            display: "grid",
            gridTemplateColumns: "repeat(4, 1fr)",
            gap: "20px",
            marginTop: "20px"
          }}
        >

          <div style={cardStyle}>
            <h3>Total Distance</h3>
            <p>42 KM</p>
          </div>

          <div style={cardStyle}>
            <h3>Total Stops</h3>
            <p>12</p>
          </div>

          <div style={cardStyle}>
            <h3>Fuel Saving</h3>
            <p>18%</p>
          </div>

          <div style={cardStyle}>
            <h3>Driver Efficiency</h3>
            <p>91%</p>
          </div>

        </div>

        <div
          style={{
            marginTop: "30px",
            display: "grid",
            gridTemplateColumns: "repeat(2, 1fr)",
            gap: "20px"
          }}
        >

          <div
            style={{
              backgroundColor: "white",
              padding: "20px",
              borderRadius: "12px",
              boxShadow: "0 2px 8px rgba(0,0,0,0.1)"
            }}
          >
            <h2>Recommended Route</h2>

            <ol>
              {result.recommended_route.map((stop, index) => (
                <li key={index}>{stop}</li>
              ))}
            </ol>
          </div>

          <div
            style={{
              backgroundColor: "white",
              padding: "20px",
              borderRadius: "12px",
              boxShadow: "0 2px 8px rgba(0,0,0,0.1)"
            }}
          >
            <h2>Prediction Metrics</h2>

            <p>
              <strong>Predicted Time:</strong>
              {" "}
              {result.predicted_time}
            </p>

            <p>
              <strong>Confidence:</strong>
              {" "}
              {result.confidence}
            </p>

            <p>
              <strong>Traffic Level:</strong>
              {" "}
              {result.traffic_level}
            </p>
          </div>

          <div
            style={{
              gridColumn: "1 / span 2",
              backgroundColor: "white",
              padding: "20px",
              borderRadius: "12px",
              boxShadow: "0 2px 8px rgba(0,0,0,0.1)"
            }}
          >
            <h2>Route Map</h2>

            <iframe
              src="http://127.0.0.1:8000/static/route_map.html"
              width="100%"
              height="500px"
              title="Route Map"
              style={{
                border: "none",
                borderRadius: "10px"
              }}
            ></iframe>

          </div>

        </div>
        </>
      )}
      <div
        style={{
          marginTop: "20px",
          backgroundColor: "white",
          padding: "20px",
          borderRadius: "12px",
          boxShadow: "0 2px 8px rgba(0,0,0,0.1)"
        }}
      >
        <h2>Weekly Visit Analytics</h2>

        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={analyticsData}>
            <XAxis dataKey="day" />
            <YAxis />
            <Tooltip />
            <Bar dataKey="visits" fill="#2563eb" />
          </BarChart>
        </ResponsiveContainer>
      </div>
      {weeklyResult && (

        <div
          style={{
            marginTop: "20px",
            backgroundColor: "white",
            padding: "20px",
            borderRadius: "12px",
            boxShadow: "0 2px 8px rgba(0,0,0,0.1)"
          }}
        >

          <h2>Weekly Route Plan</h2>

          <p><strong>Monday:</strong> {weeklyResult.monday.join(", ")}</p>

          <p><strong>Tuesday:</strong> {weeklyResult.tuesday.join(", ")}</p>

          <p><strong>Wednesday:</strong> {weeklyResult.wednesday.join(", ")}</p>

          <p><strong>Thursday:</strong> {weeklyResult.thursday.join(", ")}</p>

          <p><strong>Friday:</strong> {weeklyResult.friday.join(", ")}</p>

          <p>
            <strong>Weekly Distance:</strong>
            {" "}
            {weeklyResult.weekly_distance}
          </p>

          <p>
            <strong>Weekly Confidence:</strong>
            {" "}
            {weeklyResult.weekly_confidence}
          </p>

        </div>
      )}
    </div>
  );
}

export default App;
