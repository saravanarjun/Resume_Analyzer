
import { Upload } from "lucide-react";
import { useState } from "react";
import axios from "axios";

function App() {

  const [mode, setMode] = useState(null);

  // Single Resume
  const [resume, setResume] = useState(null);
  const [jd, setJd] = useState(null);
  const [result, setResult] = useState(null);

  // Multiple Resume Ranking
  const [resumes, setResumes] = useState([]);
  const [rankingResults, setRankingResults] = useState([]);

  const [loading, setLoading] = useState(false);
  const [selectedCandidate, setSelectedCandidate] = useState(null);

  const handleAnalyze = async () => {

    if (!resume || !jd) {
      alert("Please upload Resume and JD");
      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();

      formData.append("resume", resume);
      formData.append("jd", jd);

      const response = await axios.post(
        "http://127.0.0.1:8000/screen-resume",
        formData
      );

      setResult(response.data);

    } catch (error) {

      console.log(error);

      alert("Backend Error");

    } finally {

      setLoading(false);

    }
  };

  const handleRanking = async () => {

    if (resumes.length === 0 || !jd) {
      alert("Please upload Resumes and JD");
      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();

      resumes.forEach((file) => {
        formData.append("resumes", file);
      });

      formData.append("jd", jd);

      const response = await axios.post(
        "http://127.0.0.1:8000/rank-resumes",
        formData
      );

      setRankingResults(response.data.rankings);

    } catch (error) {

      console.log(error);

      alert("Ranking Error");

    } finally {

      setLoading(false);

    }
  };

  return (

    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-950 p-6">

      <div className="max-w-6xl mx-auto">

        <h1 className="text-5xl font-bold text-center text-white mb-3">
          AI Resume Screening
        </h1>

        <p className="text-center text-gray-400 mb-12">
          Single Candidate Analysis & Bulk Resume Ranking
        </p>

        {/* MODE CARDS */}

        <div className="grid md:grid-cols-2 gap-6 mb-10">

          <div
            onClick={() => setMode("single")}
            className="
            cursor-pointer
            bg-white/10
            border border-white/10
            rounded-3xl
            p-8
            text-center
            hover:scale-105
            transition-all
            "
          >
            <h2 className="text-2xl font-bold text-white">
              Single Resume Analysis
            </h2>

            <p className="text-gray-400 mt-3">
              Analyze one candidate in detail
            </p>

          </div>

          <div
            onClick={() => setMode("multiple")}
            className="
            cursor-pointer
            bg-white/10
            border border-white/10
            rounded-3xl
            p-8
            text-center
            hover:scale-105
            transition-all
            "
          >
            <h2 className="text-2xl font-bold text-white">
              Resume Ranking
            </h2>

            <p className="text-gray-400 mt-3">
              Rank multiple candidates automatically
            </p>

          </div>

        </div>

        {/* SINGLE RESUME */}

        {mode === "single" && (

          <div className="bg-white/10 rounded-3xl p-8 border border-white/10">

            <div className="grid md:grid-cols-2 gap-8">

              <div>

                <label className="text-white font-semibold mb-3 block">
                  Resume PDF
                </label>

                <label className="flex flex-col items-center justify-center h-48 border-2 border-dashed border-blue-400 rounded-2xl cursor-pointer">

                  <Upload size={40} className="text-blue-400" />

                  <span className="text-gray-300 mt-3">
                    {resume ? resume.name : "Upload Resume"}
                  </span>

                  <input
                    type="file"
                    hidden
                    accept=".pdf"
                    onChange={(e) =>
                      setResume(e.target.files[0])
                    }
                  />

                </label>

              </div>

              <div>

                <label className="text-white font-semibold mb-3 block">
                  Job Description
                </label>

                <label className="flex flex-col items-center justify-center h-48 border-2 border-dashed border-cyan-400 rounded-2xl cursor-pointer">

                  <Upload size={40} className="text-cyan-400" />

                  <span className="text-gray-300 mt-3">
                    {jd ? jd.name : "Upload JD"}
                  </span>

                  <input
                    type="file"
                    hidden
                    accept=".txt"
                    onChange={(e) =>
                      setJd(e.target.files[0])
                    }
                  />

                </label>

              </div>

            </div>

            <div className="text-center mt-8">

              <button
                onClick={handleAnalyze}
                disabled={loading}
                className="px-8 py-4 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-xl text-white font-semibold"
              >
                {loading ? "Analyzing..." : "Analyze Resume"}
              </button>

            </div>

          </div>

        )}

        {/* MULTIPLE RESUME */}

        {mode === "multiple" && (

          <div className="bg-white/10 rounded-3xl p-8 border border-white/10">

            <div className="space-y-6">

              <label className="text-white font-semibold block">
                Upload Multiple Resumes
              </label>

              <label className="flex flex-col items-center justify-center h-56 border-2 border-dashed border-purple-400 rounded-2xl cursor-pointer">

                <Upload size={40} className="text-purple-400" />

                <span className="text-gray-300 mt-3">
                  Upload Multiple PDFs
                </span>

                <input
                  type="file"
                  multiple
                  hidden
                  accept=".pdf"
                  onChange={(e) =>
                    setResumes(
                      Array.from(e.target.files)
                    )
                  }
                />

              </label>

              {resumes.length > 0 && (

                <div className="space-y-2">

                  {resumes.map((file,index)=>(
                    <div
                      key={index}
                      className="bg-white/5 p-3 rounded-lg text-gray-300"
                    >
                      📄 {file.name}
                    </div>
                  ))}

                </div>

              )}

              <label className="text-white font-semibold block">
                Job Description
              </label>

              <input
                type="file"
                accept=".txt"
                onChange={(e)=>
                  setJd(e.target.files[0])
                }
                className="text-white"
              />

              <button
                onClick={handleRanking}
                className="w-full py-4 bg-gradient-to-r from-purple-500 to-pink-500 rounded-xl text-white font-semibold"
              >
                Rank Candidates
              </button>

            </div>

          </div>

        )}

        {/* SINGLE RESULT */}

        {result && (

          <div className="grid md:grid-cols-2 gap-6 mt-10">

            <div className="bg-white/10 rounded-2xl p-6">

              <h2 className="text-xl font-bold text-white mb-4">
                Candidate Details
              </h2>

              <p className="text-gray-300">
                {result.resume?.name}
              </p>

            </div>

            <div className="bg-white/10 rounded-2xl p-6">

              <h2 className="text-xl font-bold text-white mb-4">
                Overall Score
              </h2>

              <div className="text-6xl font-bold text-cyan-400">
                {result.score?.overall_score}%
              </div>

            </div>

          </div>

        )}

        {/* RANKING RESULTS */}

        {rankingResults.length > 0 && (

          <div className="mt-10">

            <h2 className="text-3xl font-bold text-white mb-6">
              Candidate Rankings
            </h2>

            <div className="space-y-4">

              {rankingResults.map((candidate,index)=>(

                <div
                  key={index}
                  onClick={() => {

                    console.log("CLICKED", candidate);

                    setSelectedCandidate(candidate);

                  }}
                  className="
                    bg-white/10
                    border border-white/10
                    rounded-2xl
                    p-5
                    cursor-pointer
                    hover:bg-white/20
                    transition-all
                  "
                >

                  <div className="flex justify-between items-center">

                    <h3 className="text-white font-semibold text-lg">

                      #{index + 1} {candidate.name}

                    </h3>

                    <span className="text-green-400 text-2xl font-bold">

                      {candidate.score?.overall_score}%

                    </span>

                  </div>

                </div>

              ))}

            </div>

          </div>

        )}
        {selectedCandidate && (

  <div className="mt-8 bg-white/10 rounded-3xl p-8 border border-white/10">

    <h2 className="text-3xl font-bold text-white mb-6">
      Candidate Details
    </h2>

    <div className="grid md:grid-cols-2 gap-6">
 
      <div>

        <p className="text-gray-300 mb-3">
          <span className="text-white font-semibold">
            Name:
          </span>{" "}
          {selectedCandidate.resume?.name}
        </p>

        <p className="text-gray-300 mb-3">
          <span className="text-white font-semibold">
            Email:
          </span>{" "}
          {selectedCandidate.resume?.email}
        </p>

        <p className="text-gray-300 mb-3">
          <span className="text-white font-semibold">
            Experience:
          </span>{" "}
          {selectedCandidate.resume?.total_experience_years}
          Years
        </p>

      </div>

      <div>

        <div className="text-5xl font-bold text-cyan-400">
          {selectedCandidate.score?.overall_score}%
        </div>

        <p className="text-gray-400 mt-2">
          Overall Match Score
        </p>

      </div>

    </div>

    {selectedCandidate.resume?.skills?.length > 0 && (

      <div className="mt-6">

        <h3 className="text-xl text-white font-semibold mb-3">
          Skills
        </h3>

        <div className="flex flex-wrap gap-2">

          {selectedCandidate.resume?.skills?.map(
            (skill, index) => (

              <span
                key={index}
                className="
                  bg-cyan-500/20
                  text-cyan-300
                  px-3
                  py-1
                  rounded-full
                  text-sm
                "
              >
                {skill}
              </span>

            )
          )}

        </div>

      </div>

    )}

    {selectedCandidate.feedback?.strengths?.length > 0 && (

      <div className="mt-6">

        <h3 className="text-green-400 text-xl font-semibold mb-3">
          Strengths
        </h3>

        <ul className="list-disc pl-6 text-gray-300">

          {selectedCandidate.feedback?.strengths?.map(
            (item, index) => (
              <li key={index}>{item}</li>
            )
          )}

        </ul>

      </div>

    )}

    {selectedCandidate.feedback?.weaknesses?.length > 0 && (

      <div className="mt-6">

        <h3 className="text-red-400 text-xl font-semibold mb-3">
          Weaknesses
        </h3>

        <ul className="list-disc pl-6 text-gray-300">

          {selectedCandidate.feedback?.weaknesses?.map(
            (item, index) => (
              <li key={index}>{item}</li>
            )
          )}

        </ul>

      </div>

    )}

    {selectedCandidate.feedback?.recommendation && (

      <div className="mt-6">

        <h3 className="text-yellow-400 text-xl font-semibold mb-3">
          Recommendation
        </h3>

        <p className="text-gray-300">
          {selectedCandidate.feedback?.recommendation}
        </p>

      </div>

    )}

    {selectedCandidate.feedback?.interview_questions && (

      <div className="mt-6">

        <h3 className="text-orange-400 text-xl font-semibold mb-3">
          Interview Questions
        </h3>

        <p className="text-gray-300">
          {selectedCandidate.feedback?.interview_questions}
        </p>

      </div>

    )}

  </div>

)}

      </div>

    </div>

  );
}

export default App;

