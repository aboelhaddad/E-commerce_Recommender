import React, { createContext, useState, useEffect, useContext } from "react";
import { loginUser, registerUser } from "../services/auth_service";

export const AuthContext = createContext();

export const AuthProvider = ({ children }) => {
  const [token, setToken] = useState(localStorage.getItem("token") || null);
  const [isAuthenticated, setIsAuthenticated] = useState(!!localStorage.getItem("token"));
  const [username, setUsername] = useState(localStorage.getItem("username") || null);


  useEffect(() => {
    const existingToken = localStorage.getItem("token");
    const existingUsername = localStorage.getItem("username");
    if (existingToken) {
      setToken(existingToken);
      setIsAuthenticated(true);
      if (existingUsername) setUsername(existingUsername);
    }
  }, []);

  const login = async (usernameInput, password) => {
    const data = await loginUser(usernameInput, password);
    if (data && data.token) {
      setToken(data.token);
      setIsAuthenticated(true);
      setUsername(usernameInput);
      localStorage.setItem("token", data.token);
      localStorage.setItem("username", usernameInput);
    }
  };

  const register = async (usernameInput, password) => {
    const data = await registerUser(usernameInput, password);
    if (data && data.token) {
      setToken(data.token);
      setIsAuthenticated(true);
      setUsername(usernameInput);
      localStorage.setItem("token", data.token);
      localStorage.setItem("username", usernameInput);
    }
  };

  const logout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("username");
    setToken(null);
    setIsAuthenticated(false);
    setUsername(null);
  };

  return (
    <AuthContext.Provider
      value={{
        token,
        username,
        isAuthenticated,
        login,
        register,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);
