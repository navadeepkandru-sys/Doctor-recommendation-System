"use client";

import { useState } from "react";

export default function SymptomsPage() {
  const [symptoms, setSymptoms] = useState("");
  const [response, setResponse] = useState<any>(null);

  const analyzeSymptoms = async () => {
    try {
      const res = await fetch("http://localhost:8000/symptoms/analyze", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ symptoms })
      });

      const data = await res.json();
      setResponse(data);

    } catch (error) {
      console.error(error);
    }
  };

  return (
    <div className="p-10 max-w-2xl mx-auto">

      <h1 className="text-3xl font-bold mb-6">
        AI Doctor Recommendation
      </h1>

      <textarea
        className="border p-4 w-full rounded"
        rows={5}
        placeholder="Describe your symptoms..."
        value={symptoms}
        onChange={(e) => setSymptoms(e.target.value)}
      />

      <button
        onClick={analyzeSymptoms}
        className="bg-blue-600 text-white px-5 py-2 mt-4 rounded"
      >
        Analyze Symptoms
      </button>

      {response && (
        <div className="mt-6 p-4 border rounded">
          <h2 className="font-bold">AI Response</h2>
          <pre>{JSON.stringify(response, null, 2)}</pre>
        </div>
      )}

    </div>
  );
}