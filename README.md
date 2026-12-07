# MECHNOVA AI

**Intelligent Engineering. Faster Innovation.**

MECHNOVA AI is an AI-ready mechanical engineering platform that performs verified engineering calculations, material selection, and automated report generation. It is built for mechanical engineering students, design engineers, and industry professionals.

> All calculation results come from tested Python engineering functions — never from AI-generated guesses.

## Features (MVP v0.1)

- **Shaft Calculator** — Shear stress, angle of twist, bending stress, and Factor of Safety for a solid circular shaft under torque and bending
- **Material Explorer** — 15 real engineering materials (steels, aluminium alloys, cast irons, copper alloys, titanium) with Yield Strength, UTS, Young's Modulus, Density, and Allowable Shear Stress
- **Material-Integrated Design** — Selecting a material automatically updates the allowable stress and shear modulus ( G = E / 2(1+ν) ) in the shaft calculator
- **PDF Report Generator** — Download a professional shaft design report with inputs, results, formulas used, and a SAFE / MARGINAL / UNSAFE conclusion

## Verified Example

| Input | Value |
|---|---|
| Material | Mild Steel AISI 1018 |
| Diameter | 30 mm |
| Length | 250 mm |
| Torque | 500 Nm |
| Bending Moment | 200 Nm |

| Result | Value |
|---|---|
| Shear Stress | 94.31 MPa |
| Angle of Twist | 1.17° |
| Bending Stress | 75.45 MPa |
| Factor of Safety | 1.53 — SAFE |

Formulas: τ = 16T/(πd³) · φ = TL/(GJ) · σ = 32M/(πd³) · FoS = Allowable / Actual

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React + TypeScript + Vite |
| Backend | FastAPI + Python |
| Engineering Core | Pure Python (tested with pytest) |
| PDF Reports | ReportLab |
| Version Control | Git + GitHub |

## Project Structure

```
MECHNOVA-AI/
├── apps/web/                    # React frontend
├── backend/app/                 # FastAPI backend (API routers)
├── engineering/mechnova_engine/ # Pure Python engineering core
│   ├── shaft.py                 # Shaft calculations
│   ├── materials.py             # Material database (15 materials)
│   └── report.py                # PDF report generation
└── tests/                       # pytest tests for the engineering core
```

## How to Run

**Backend** (Terminal 1):
```powershell
cd backend
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```
Backend runs at http://127.0.0.1:8000 — API docs at http://127.0.0.1:8000/docs

**Frontend** (Terminal 2):
```powershell
cd apps\web
npm run dev
```
Frontend runs at http://localhost:5173

**Tests:**
```powershell
python -m pytest tests/ -v
```

## Roadmap

- [x] Phase 1 — Project foundation (FastAPI + React, connected)
- [x] Phase 2 — Shaft Calculator (engineering core + API + frontend)
- [x] Phase 3 — Material Explorer + PDF Report Generator (MVP v0.1)
- [ ] Phase 4 — Parametric CAD generation (CadQuery — STEP/STL export)
- [ ] Phase 5 — AI Engineering Copilot (calls the verified calculation functions)
- [ ] Phase 6 — Desktop Studio app and FEA integration

## Disclaimer

Material values are typical datasheet values and results are based on analytical formulas. This tool is for preliminary design and learning. Always verify with standard design data books and FEA before manufacturing.

## Author

Developed by **Ujjwal** — B.Tech, Mechanical Engineering (AKTU)
GitHub: [@Rajwanshujjwal](https://github.com/Rajwanshujjwal)