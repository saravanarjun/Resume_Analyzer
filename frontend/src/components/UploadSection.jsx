import { useState } from "react";
import { screenResume } from "../services/api";

export default function UploadSection({
  setResult,
}) {

  const [resume, setResume] =
    useState(null);

  const [jd, setJd] =
    useState(null);

  const [loading, setLoading] =
    useState(false);

  const handleSubmit = async () => {

    if (!resume || !jd) {

      alert(
        "Upload Resume and JD"
      );

      return;
    }

    try {

      setLoading(true);

      const data =
        await screenResume(
          resume,
          jd
        );

      setResult(data);

    } catch (error) {

      console.error(error);

      alert(
        "Backend Error"
      );

    } finally {

      setLoading(false);

    }
  };

  return (

    <div className="bg-white rounded-xl shadow p-6">

      <h2 className="text-2xl font-bold mb-6">

        Resume Screening

      </h2>

      <div className="space-y-4">

        <div>

          <label className="font-medium">

            Resume PDF

          </label>

          <input
            type="file"
            accept=".pdf"
            className="mt-2 block w-full"
            onChange={(e) =>
              setResume(
                e.target.files[0]
              )
            }
          />

        </div>

        <div>

          <label className="font-medium">

            Job Description

          </label>

          <input
            type="file"
            accept=".txt"
            className="mt-2 block w-full"
            onChange={(e) =>
              setJd(
                e.target.files[0]
              )
            }
          />

        </div>

        <button

          onClick={handleSubmit}

          disabled={loading}

          className="bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700"

        >

          {loading
            ? "Analyzing..."
            : "Analyze Resume"}

        </button>

      </div>

    </div>

  );
}