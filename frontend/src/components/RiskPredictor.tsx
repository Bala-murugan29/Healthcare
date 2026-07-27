"use client";

import React, { useState } from "react";

export type FormData = {
  age: string;
  gender: string;
  height_cm: string;
  weight_kg: string;
  bmi_baseline: string;
  steps: string;
  sleep_hours: string;
  stress_level: string;
  systolic_bp: string;
  resting_heart_rate: string;
  sugar_intake_g: string;
  smoking_status: string;
  alcohol_use: string;
  baseline_activity_level: string;
};

interface Props {
  onSubmit: (data: FormData) => void;
  isLoading: boolean;
}

export default function RiskPredictor({ onSubmit, isLoading }: Props) {
  const [formData, setFormData] = useState<FormData>({
    age: "",
    gender: "Male",
    height_cm: "",
    weight_kg: "",
    bmi_baseline: "",
    steps: "",
    sleep_hours: "",
    stress_level: "",
    systolic_bp: "",
    resting_heart_rate: "",
    sugar_intake_g: "",
    smoking_status: "Never",
    alcohol_use: "Non-drinker",
    baseline_activity_level: "Sedentary",
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const loadSampleData = () => {
    setFormData({
      age: "45",
      gender: "Male",
      height_cm: "175",
      weight_kg: "85",
      bmi_baseline: "27.8",
      steps: "4500",
      sleep_hours: "6",
      stress_level: "8",
      systolic_bp: "145",
      resting_heart_rate: "82",
      sugar_intake_g: "65",
      smoking_status: "Former",
      alcohol_use: "Occasional",
      baseline_activity_level: "Lightly Active",
    });
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <div className="glass-panel" style={{ padding: "32px", animationDelay: "0.1s" }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "24px" }}>
        <h2 className="text-holographic" style={{ fontSize: "1.5rem", textTransform: "uppercase" }}>Biometric Scanner</h2>
        <button type="button" onClick={loadSampleData} className="btn-secondary" style={{ fontSize: "0.75rem" }}>
          INJECT TEST DATA
        </button>
      </div>

      <form onSubmit={handleSubmit} style={{ display: "flex", flexDirection: "column", gap: "32px" }}>
        
        {/* Demographics */}
        <div>
          <h3 className="text-holographic" style={{ fontSize: "1rem", marginBottom: "16px", color: "var(--accent-secondary)" }}>Base Demographics</h3>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: "16px" }}>
            <div className="input-group">
              <label className="input-label" htmlFor="age">Age</label>
              <input type="number" id="age" name="age" className="input-field" required value={formData.age} onChange={handleChange} />
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="gender">Gender</label>
              <select id="gender" name="gender" className="input-field" value={formData.gender} onChange={handleChange}>
                <option value="Male">Male</option>
                <option value="Female">Female</option>
              </select>
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="height_cm">Height (cm)</label>
              <input type="number" id="height_cm" name="height_cm" className="input-field" required value={formData.height_cm} onChange={handleChange} />
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="weight_kg">Weight (kg)</label>
              <input type="number" id="weight_kg" name="weight_kg" className="input-field" required value={formData.weight_kg} onChange={handleChange} />
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="bmi_baseline">BMI Baseline</label>
              <input type="number" id="bmi_baseline" name="bmi_baseline" step="0.1" className="input-field" required value={formData.bmi_baseline} onChange={handleChange} />
            </div>
          </div>
        </div>

        {/* Daily Metrics */}
        <div>
          <h3 className="text-holographic" style={{ fontSize: "1rem", marginBottom: "16px", color: "var(--accent-secondary)" }}>Telemetry Data</h3>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: "16px" }}>
            <div className="input-group">
              <label className="input-label" htmlFor="steps">Steps / Cycle</label>
              <input type="number" id="steps" name="steps" className="input-field" required value={formData.steps} onChange={handleChange} />
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="sleep_hours">Rest Cycle (Hrs)</label>
              <input type="number" id="sleep_hours" name="sleep_hours" step="0.1" className="input-field" required value={formData.sleep_hours} onChange={handleChange} />
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="stress_level">Cortisol/Stress (1-10)</label>
              <input type="number" id="stress_level" name="stress_level" step="0.1" className="input-field" required value={formData.stress_level} onChange={handleChange} />
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="systolic_bp">Systolic Pressure</label>
              <input type="number" id="systolic_bp" name="systolic_bp" className="input-field" required value={formData.systolic_bp} onChange={handleChange} />
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="resting_heart_rate">Resting HR</label>
              <input type="number" id="resting_heart_rate" name="resting_heart_rate" className="input-field" required value={formData.resting_heart_rate} onChange={handleChange} />
            </div>
          </div>
        </div>

        {/* Lifestyle */}
        <div>
          <h3 className="text-holographic" style={{ fontSize: "1rem", marginBottom: "16px", color: "var(--accent-secondary)" }}>Habitual Variables</h3>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: "16px" }}>
            <div className="input-group">
              <label className="input-label" htmlFor="sugar_intake_g">Sugar Intake (g)</label>
              <input type="number" id="sugar_intake_g" name="sugar_intake_g" step="0.1" className="input-field" required value={formData.sugar_intake_g} onChange={handleChange} />
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="smoking_status">Toxin Exposure (Smoke)</label>
              <select id="smoking_status" name="smoking_status" className="input-field" value={formData.smoking_status} onChange={handleChange}>
                <option value="Never">Never</option>
                <option value="Former">Former</option>
                <option value="Current">Current</option>
              </select>
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="alcohol_use">Toxin Exposure (Alcohol)</label>
              <select id="alcohol_use" name="alcohol_use" className="input-field" value={formData.alcohol_use} onChange={handleChange}>
                <option value="Non-drinker">Non-drinker</option>
                <option value="Occasional">Occasional</option>
                <option value="Regular">Regular</option>
              </select>
            </div>
            <div className="input-group">
              <label className="input-label" htmlFor="baseline_activity_level">Activity Baseline</label>
              <select id="baseline_activity_level" name="baseline_activity_level" className="input-field" value={formData.baseline_activity_level} onChange={handleChange}>
                <option value="Sedentary">Sedentary</option>
                <option value="Lightly Active">Lightly Active</option>
                <option value="Active">Active</option>
                <option value="Very Active">Very Active</option>
              </select>
            </div>
          </div>
        </div>

        <button type="submit" className="btn-primary" disabled={isLoading} style={{ alignSelf: "flex-start", marginTop: "8px" }}>
          {isLoading ? (
            <span style={{ display: "flex", alignItems: "center", gap: "8px" }}>
              <div className="spinner" style={{ width: "20px", height: "20px", borderWidth: "2px" }}></div>
              EXECUTING ML MODELS...
            </span>
          ) : (
            "INITIATE RISK ANALYSIS"
          )}
        </button>
      </form>
    </div>
  );
}
