import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const screenResume = async (
  resumeFile,
  jdFile
) => {

  const formData = new FormData();

  formData.append(
    "resume",
    resumeFile
  );

  formData.append(
    "jd",
    jdFile
  );

  const response = await API.post(

    "/screen-resume",

    formData,

    {
      headers: {
        "Content-Type":
          "multipart/form-data",
      },
    }

  );

  return response.data;
};