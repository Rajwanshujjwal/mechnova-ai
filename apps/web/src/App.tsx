import { useEffect, useState } from "react";

type BackendData = {
  project: string;
  status: string;
  message: string;
};

type ShaftResult = {
  diameter_mm: number;
  length_mm: number;
  torque_nm: number;
  polar_moment_J_m4: number;
  shear_stress_mpa: number;
  angle_of_twist_rad: number;
  angle_of_twist_deg: number;
  bending_stress_mpa: number;
  factor_of_safety: number;
};

const navy = "#0f2a44";
const orange = "#ff7a00";

export default function App() {
  const [backend, setBackend] = useState<BackendData | null>(null);
  const [error, setError] = useState("");

  const [diameter, setDiameter] = useState(30);
  const [length, setLength] = useState(250);
  const [torque, setTorque] = useState(500);
  const [bending, setBending] = useState(200);
  const [shearModulus, setShearModulus] = useState(79);
  const [allowable, setAllowable] = useState(144.34);

  const [result, setResult] = useState<ShaftResult | null>(null);
  const [calcError, setCalcError] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/")
      .then((res) => res.json())
      .then((data) => setBackend(data))
      .catch(() => setError("Backend se connect nahi ho pa raha hai"));
  }, []);

  async function calculate() {
    setLoading(true);
    setCalcError("");
    setResult(null);
    try {
      const res = await fetch("http://127.0.0.1:8000/api/shaft/calculate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          diameter_mm: diameter,
          length_mm: length,
          torque_nm: torque,
          bending_moment_nm: bending,
          shear_modulus_gpa: shearModulus,
          allowable_shear_mpa: allowable,
        }),
      });
      if (!res.ok) {
        const data = await res.json();
        throw new Error(data.detail || "Calculation failed");
      }
      const data: ShaftResult = await res.json();
      setResult(data);
    } catch (e) {
      setCalcError(e instanceof Error ? e.message : "Calculation failed");
    } finally {
      setLoading(false);
    }
  }

  const fosStatus =
    result === null
      ? ""
      : result.factor_of_safety >= 1.5
        ? "SAFE"
        : result.factor_of_safety >= 1
          ? "MARGINAL"
          : "UNSAFE";

  const fosColor =
    fosStatus === "SAFE" ? "green" : fosStatus === "MARGINAL" ? "orange" : "red";

  const inputStyle = { padding: "8px", width: "100%", boxSizing: "border-box" as const };

  return (
    <div style={{ fontFamily: "Arial, sans-serif", background: "#f2f4f7", minHeight: "100vh", margin: 0 }}>
      <header style={{ background: navy, color: "white", padding: "20px 32px" }}>
        <h1 style={{ margin: 0 }}>MECHNOVA AI</h1>
        <p style={{ margin: "4px 0 0", color: "#ffb066" }}>
          Intelligent Engineering. Faster Innovation.
        </p>
      </header>

      <main style={{ maxWidth: "900px", margin: "24px auto", padding: "0 16px" }}>
        <div style={{ background: "white", padding: "16px 20px", borderRadius: "8px", marginBottom: "20px" }}>
          {backend ? (
            <p style={{ margin: 0 }}>
              Backend: <b>{backend.status}</b> — {backend.message}
            </p>
          ) : (
            <p style={{ margin: 0, color: "red" }}>{error || "Backend se connect ho raha hai..."}</p>
          )}
        </div>

        <div style={{ background: "white", padding: "20px", borderRadius: "8px" }}>
          <h2 style={{ marginTop: 0, color: navy }}>Shaft Calculator</h2>
          <p style={{ color: "#555" }}>
            Torque, bending aur diameter daalo — shear stress, angle of twist aur Factor of Safety milega.
          </p>

          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "12px" }}>
            <label>Diameter (mm)
              <input type="number" style={inputStyle} value={diameter} onChange={(e) => setDiameter(Number(e.target.value))} />
            </label>
            <label>Length (mm)
              <input type="number" style={inputStyle} value={length} onChange={(e) => setLength(Number(e.target.value))} />
            </label>
            <label>Torque (Nm)
              <input type="number" style={inputStyle} value={torque} onChange={(e) => setTorque(Number(e.target.value))} />
            </label>
            <label>Bending Moment (Nm)
              <input type="number" style={inputStyle} value={bending} onChange={(e) => setBending(Number(e.target.value))} />
            </label>
            <label>Shear Modulus G (GPa) — Steel = 79
              <input type="number" style={inputStyle} value={shearModulus} onChange={(e) => setShearModulus(Number(e.target.value))} />
            </label>
            <label>Allowable Shear Stress (MPa)
              <input type="number" style={inputStyle} value={allowable} onChange={(e) => setAllowable(Number(e.target.value))} />
            </label>
          </div>

          <button
            onClick={calculate}
            disabled={loading}
            style={{ marginTop: "16px", background: orange, color: "white", border: "none", padding: "12px 24px", fontSize: "16px", borderRadius: "6px", cursor: "pointer" }}
          >
            {loading ? "Calculating..." : "Calculate"}
          </button>

          {calcError && <p style={{ color: "red" }}>Error: {calcError}</p>}

          {result && (
            <div style={{ marginTop: "20px", borderTop: "1px solid #ddd", paddingTop: "16px" }}>
              <h3 style={{ color: navy, marginTop: 0 }}>Results</h3>
              <p>Shear Stress: <b>{result.shear_stress_mpa.toFixed(2)} MPa</b></p>
              <p>Angle of Twist: <b>{result.angle_of_twist_deg.toFixed(2)}° ({result.angle_of_twist_rad.toFixed(4)} rad)</b></p>
              <p>Bending Stress: <b>{result.bending_stress_mpa.toFixed(2)} MPa</b></p>
              <p>Polar Moment J: <b>{result.polar_moment_J_m4.toExponential(2)} m⁴</b></p>
              <p>
                Factor of Safety: <b style={{ color: fosColor }}>{result.factor_of_safety.toFixed(2)} — {fosStatus}</b>
              </p>
              <p style={{ fontSize: "13px", color: "#555" }}>
                Formulas: τ = 16T / (πd³) &nbsp;|&nbsp; φ = TL / (GJ) &nbsp;|&nbsp; σ = 32M / (πd³) &nbsp;|&nbsp; FoS = Allowable / Actual
              </p>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}