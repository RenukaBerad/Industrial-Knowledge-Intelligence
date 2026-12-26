import API from "./api";

export const uploadDocument = (file) => {
  const formData = new FormData();

  formData.append("file", file);

  return API.post("/upload", formData);
};
export const getDocuments = () => {
  return API.get("/documents");
};
export const deleteDocument = (documentName) => {
  return API.delete(`/documents/${encodeURIComponent(documentName)}`);
};
export const sendChatMessage = (question) => {
  return API.post("/chat", {
    question: question,
  });
};
