"use client";

import { useState } from "react";

export default function SymptomsPage() {
  const [symptoms, setSymptoms] = useState("");
  const [location, setLocation] = useState("Chennai");
  const [response, setResponse] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyzeSymptoms = async () => {
    setLoading(true);
    setError("");
    setResponse(null);

    try {
      const res = await fetch("http://localhost:8000/symptoms/analyze", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ symptoms, location }),
      });

      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Something went wrong");

      setResponse(data);
    } catch (err: any) {
      setError(err.message);
    }

    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-100 via-white to-purple-100 flex flex-col items-center justify-center px-4">

      {/* Title */}
      <h1 className="text-5xl font-extrabold text-center text-blue-700 mb-10 drop-shadow-sm">
        🧠 AI Doctor Recommendation
      </h1>

      {/* Main Card */}
      <div className="w-full max-w-3xl bg-white/80 backdrop-blur-lg shadow-2xl rounded-3xl p-8 border border-gray-100">

        {/* Symptoms */}
        <textarea
          className="w-full border border-gray-300 p-4 rounded-xl mb-4 focus:outline-none focus:ring-2 focus:ring-blue-500 transition"
          rows={4}
          placeholder="Describe your symptoms in detail..."
          value={symptoms}
          onChange={(e) => setSymptoms(e.target.value)}
        />

        {/* Location */}
        <input
          className="w-full border border-gray-300 p-3 rounded-xl mb-6 focus:outline-none focus:ring-2 focus:ring-blue-500 transition"
          placeholder="Enter your location"
          value={location}
          onChange={(e) => setLocation(e.target.value)}
        />

        {/* Button */}
        <button
          onClick={analyzeSymptoms}
          disabled={loading}
          className={`w-full py-3 rounded-xl font-semibold text-white transition-all duration-300 flex items-center justify-center gap-2
            ${
              loading
                ? "bg-blue-400 cursor-not-allowed"
                : "bg-blue-600 hover:bg-blue-700 hover:scale-[1.02]"
            }`}
        >
          {loading && (
            <span className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin"></span>
          )}
          {loading ? "Analyzing..." : "Analyze Symptoms"}
        </button>
      </div>

      {/* Error */}
      {error && (
        <div className="mt-6 text-red-600 font-semibold text-center">
          ❌ {error}
        </div>
      )}

      {/* Response */}
      {response && (
        <div className="mt-10 w-full max-w-4xl space-y-6">

          {/* Specialty */}
          <div className="bg-white shadow-xl rounded-2xl p-6 hover:shadow-2xl transition">
            <h2 className="text-xl font-semibold text-blue-600 mb-2">
              🩺 Recommended Specialist
            </h2>
            <p className="text-2xl font-bold text-gray-800">
              {response.specialty}
            </p>
          </div>

          {/* Symptoms */}
          <div className="bg-white shadow-xl rounded-2xl p-6 hover:shadow-2xl transition">
            <h2 className="text-xl font-semibold text-blue-600 mb-2">
              📋 Extracted Symptoms
            </h2>
            <p className="whitespace-pre-line text-gray-700 leading-relaxed">
              {response.symptoms}
            </p>
          </div>

          {/* Doctors */}
          <div className="bg-white shadow-xl rounded-2xl p-6 hover:shadow-2xl transition">
            <h2 className="text-xl font-semibold text-blue-600 mb-4">
              👨‍⚕️ Doctors Near You
            </h2>

            {response.doctors?.length > 0 ? (
              <div className="grid md:grid-cols-2 gap-4">
                {response.doctors.map((doc: any, index: number) => (
                  <div
                    key={index}
                    className="border rounded-xl p-4 hover:shadow-lg transition bg-gray-50"
                  >
                    <h3 className="text-lg font-bold text-gray-800">
                      {doc.name}
                    </h3>
                    <p className="text-gray-600">{doc.address}</p>
                    <p className="text-yellow-500 font-medium mt-1">
                      ⭐ {doc.rating || "N/A"}
                    </p>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-gray-500">No doctors found</p>
            )}
          </div>

        </div>
      )}

    </div>
  );
}