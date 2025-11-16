import React, { useContext, useEffect } from "react";
import { AuthContext } from "../context/AuthContext";
import AuthForm from "../components/AuthForm";

const RegisterPage = () => {
  const { isAuthenticated } = useContext(AuthContext);

  useEffect(() => {
    if (isAuthenticated) {
      window.location.href = "/home";
    }
  }, [isAuthenticated]);

  return (
    <div className="page-center">
      <AuthForm mode="register" />
      <p>
        Already have an account?{" "}
        <a href="/login">Login here</a>
      </p>
    </div>
  );
};

export default RegisterPage;
