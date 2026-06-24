import { useState } from "react";

import UploadSection from "../components/UploadSection";

export default function SingleResume() {

  const [result, setResult] =
    useState(null);

  return (

    <div className="min-h-screen bg-gray-100 p-8">

      <UploadSection
        setResult={setResult}
      />

      {result && (

        <pre className="mt-8 bg-white p-4 rounded shadow overflow-auto">

          {JSON.stringify(
            result,
            null,
            2
          )}

        </pre>

      )}

    </div>

  );
}