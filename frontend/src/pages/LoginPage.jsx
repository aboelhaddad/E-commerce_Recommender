import React, { useContext, useEffect } from "react";
import { AuthContext } from "../context/AuthContext";
import AuthForm from "../components/AuthForm";

const LoginPage = () => {
  const { isAuthenticated } = useContext(AuthContext);

  useEffect(() => {
    if (isAuthenticated) {
      window.location.href = "/home";
    }
  }, [isAuthenticated]);

  return (
    <div className="page-center">
      <AuthForm mode="login" />
      <p>
        Don’t have an account?{" "}
        <a href="/register">Register here</a>
      </p>
    </div>
  );
};


export default LoginPage;
