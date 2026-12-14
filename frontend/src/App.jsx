
import React, { useState } from "react";

function App() {
  const [form, setForm] = useState({
    N: "",
    P: "",
    K: "",
    temperature: "",
    humidity: "",
    ph: "",
    rainfall: ""
  });

  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const fields = [
    { name: "N", label: "Nitrogen (N)" },
    { name: "P", label: "Phosphorus (P)" },
    { name: "K", label: "Potassium (K)" },
    { name: "temperature", label: "Temperature (°C)" },
    { name: "humidity", label: "Humidity (%)" },
    { name: "ph", label: "Soil pH" },
    { name: "rainfall", label: "Rainfall (mm)" }
  ];

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResult("");

    try {
      const response = await fetch(
        "YOUR_BACKEND_API_URL/predict",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify(
            Object.fromEntries(
              Object.entries(form).map(
                ([key, value]) => [key, Number(value)]
              )
            )
          )
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Prediction failed");
      }

      setResult(data.recommended_crop);

    } catch (error) {
      setResult("Error: " + error.message);
    }

    setLoading(false);
  };

  return (
    <div className="app">
      <header className="header">
        <h1>🌱 AgriMind</h1>
        <p>Smart Agriculture Platform</p>
      </header>

      <main className="container">
        <section className="welcome">
          <h2>Grow Smarter with AI</h2>
          <p>
            Discover the most suitable crop
            for your soil and climate conditions.
          </p>
        </section>

        <section className="prediction-card">
          <h2>Crop Prediction</h2>
          <p>Enter your agricultural parameters.</p>

          <form onSubmit={handleSubmit}>
            {fields.map((field) => (
              <div className="form-group" key={field.name}>
                <label>{field.label}</label>
                <input
                  type="number"
                  step="any"
                  name={field.name}
                  value={form[field.name]}
                  onChange={handleChange}
                  placeholder={"Enter " + field.label}
                  required
                />
              </div>
            ))}

            <button type="submit" disabled={loading}>
              {loading ? "Predicting..." : "🌾 Predict My Crop"}
            </button>
          </form>

          {result && (
            <div className="result">
              <h3>Prediction Result</h3>
              <p>{result}</p>
            </div>
          )}
        </section>
      </main>

      <footer>
        <p>AgriMind © 2026 | Powered by Machine Learning</p>
      </footer>
    </div>
  );
}

export default App;
