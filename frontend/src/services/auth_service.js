import apiClient from "./api_client";


export async function registerUser(username, password) {
  const response = await apiClient.post("/auth/register", {
    username,
    password,
  });
  return response.data;
}


export async function loginUser(username, password) {
  const response = await apiClient.post("/auth/login", {
    username,
    password,
  });
  return response.data; 
}


export function logoutUser() {
  localStorage.removeItem("token");
}
