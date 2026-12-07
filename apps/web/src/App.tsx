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

type Material = {
  id: string;
  name: string;
  category: string;
  yield_mpa: number;
  uts_mpa: number;
  elastic_modulus_gpa: number;
  density_kg_m3: number;
  thermal_conductivity_w_mk: number;
  poisson_ratio: number;
  notes: string;
  allowable_shear_mpa: number;
};

const navy = "#0f2a44";
const orange = "#ff7a00";
const materialCategories = [
  "Steel",
  "Stainless Steel",
  "Aluminium",
  "Cast Iron",
  "Copper",
  "Copper Alloy",
  "Titanium",
];

export default function App() {
  const [backend, setBackend] = useState<BackendData | null>(null);
  const [error, setError] = useState("");
  const [materials, setMaterials] = useState<Material[]>([]);
  const [materialsError, setMaterialsError] = useState("");
  const [selectedMaterialId, setSelectedMaterialId] = useState("mild-steel-1018");
  const [materialSearch, setMaterialSearch] = useState("");
  const [materialCategory, setMaterialCategory] = useState("All");

  const [diameter, setDiameter] = useState(30);
  const [length, setLength] = useState(250);
  const [torque, setTorque] = useState(500);
  const [bending, setBending] = useState(200);
  const [shearModulus, setShearModulus] = useState(79);
  const [allowable, setAllowable] = useState(144.34);

  const [result, setResult] = useState<ShaftResult | null>(null);
  const [calcError, setCalcError] = useState("");
  const [loading, setLoading] = useState(false);
  const [reportError, setReportError] = useState("");
  const [reportLoading, setReportLoading] = useState(false);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/")
      .then((res) => res.json())
      .then((data) => setBackend(data))
      .catch(() => setError("Backend se connect nahi ho pa raha hai"));

    fetch("http://127.0.0.1:8000/api/materials")
      .then((res) => {
        if (!res.ok) {
          throw new Error("Materials request failed");
        }
        return res.json() as Promise<Material[]>;
      })
      .then((data) => {
        setMaterials(data);
        const defaultMaterial = data.find((material) => material.id === "mild-steel-1018");
        if (defaultMaterial) {
          setAllowable(defaultMaterial.allowable_shear_mpa);
          setShearModulus(
            Math.round(
              (defaultMaterial.elastic_modulus_gpa /
                (2 * (1 + defaultMaterial.poisson_ratio))) *
                10,
            ) / 10,
          );
        }
      })
      .catch(() => setMaterialsError("Materials load nahi ho paye"));
  }, []);

  function selectMaterial(materialId: string) {
    setSelectedMaterialId(materialId);
    const material = materials.find((item) => item.id === materialId);
    if (material) {
      setAllowable(material.allowable_shear_mpa);
      setShearModulus(
        Math.round(
          (material.elastic_modulus_gpa / (2 * (1 + material.poisson_ratio))) * 10,
        ) / 10,
      );
    }
  }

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

  async function downloadReport() {
    setReportLoading(true);
    setReportError("");
    try {
      const selectedMaterial = materials.find(
        (material) => material.id === selectedMaterialId,
      );
      const res = await fetch("http://127.0.0.1:8000/api/report/shaft", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          diameter_mm: diameter,
          length_mm: length,
          torque_nm: torque,
          bending_moment_nm: bending,
          shear_modulus_gpa: shearModulus,
          allowable_shear_mpa: allowable,
          material_name: selectedMaterial?.name ?? "Mild Steel AISI 1018",
        }),
      });
      if (!res.ok) {
        throw new Error((await res.text()) || "Report download failed");
      }

      const url = window.URL.createObjectURL(await res.blob());
      const link = document.createElement("a");
      link.href = url;
      link.download = "mechnova_shaft_report.pdf";
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.setTimeout(() => window.URL.revokeObjectURL(url), 1000);
    } catch (e) {
      setReportError(e instanceof Error ? e.message : "Report download failed");
    } finally {
      setReportLoading(false);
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
  const filteredMaterials = materials.filter((material) => {
    const matchesName = material.name.toLowerCase().includes(materialSearch.toLowerCase());
    const matchesCategory =
      materialCategory === "All" || material.category === materialCategory;
    return matchesName && matchesCategory;
  });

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

          <label style={{ display: "block", marginBottom: "12px" }}>
            Material
            <select
              style={inputStyle}
              value={selectedMaterialId}
              onChange={(e) => selectMaterial(e.target.value)}
            >
              {materials.length > 0 ? (
                materials.map((material) => (
                  <option key={material.id} value={material.id}>
                    {material.name}
                  </option>
                ))
              ) : (
                <option value="mild-steel-1018">Mild Steel 1018</option>
              )}
            </select>
          </label>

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
              <button
                onClick={downloadReport}
                disabled={reportLoading}
                style={{ marginTop: "16px", background: navy, color: "white", border: "none", padding: "12px 24px", fontSize: "16px", borderRadius: "6px", cursor: "pointer" }}
              >
                {reportLoading ? "Generating PDF..." : "Download PDF Report"}
              </button>
              {reportError && <p style={{ color: "red" }}>Error: {reportError}</p>}
            </div>
          )}
        </div>

        <div style={{ background: "white", padding: "20px", borderRadius: "8px", marginTop: "20px" }}>
          <h2 style={{ marginTop: 0, color: navy }}>Material Explorer</h2>
          {materialsError && <p style={{ color: "red" }}>{materialsError}</p>}
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "12px", marginBottom: "16px" }}>
            <label>
              Search by material name
              <input
                type="search"
                style={inputStyle}
                value={materialSearch}
                onChange={(e) => setMaterialSearch(e.target.value)}
              />
            </label>
            <label>
              Category
              <select
                style={inputStyle}
                value={materialCategory}
                onChange={(e) => setMaterialCategory(e.target.value)}
              >
                <option value="All">All</option>
                {materialCategories.map((category) => (
                  <option key={category} value={category}>
                    {category}
                  </option>
                ))}
              </select>
            </label>
          </div>
          <p style={{ color: "#555" }}>{materials.length} materials</p>
          <div style={{ overflowX: "auto" }}>
            <table style={{ width: "100%", borderCollapse: "collapse", textAlign: "left" }}>
              <thead>
                <tr>
                  {["Material", "Category", "Yield (MPa)", "UTS (MPa)", "E (GPa)", "Density (kg/m3)", "Allowable Shear (MPa)"].map((heading) => (
                    <th key={heading} style={{ borderBottom: "2px solid #ddd", padding: "8px" }}>
                      {heading}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {filteredMaterials.map((material) => (
                  <tr key={material.id}>
                    <td style={{ borderBottom: "1px solid #eee", padding: "8px" }}>{material.name}</td>
                    <td style={{ borderBottom: "1px solid #eee", padding: "8px" }}>{material.category}</td>
                    <td style={{ borderBottom: "1px solid #eee", padding: "8px" }}>{material.yield_mpa}</td>
                    <td style={{ borderBottom: "1px solid #eee", padding: "8px" }}>{material.uts_mpa}</td>
                    <td style={{ borderBottom: "1px solid #eee", padding: "8px" }}>{material.elastic_modulus_gpa}</td>
                    <td style={{ borderBottom: "1px solid #eee", padding: "8px" }}>{material.density_kg_m3}</td>
                    <td style={{ borderBottom: "1px solid #eee", padding: "8px" }}>{material.allowable_shear_mpa}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </main>
    </div>
  );
}