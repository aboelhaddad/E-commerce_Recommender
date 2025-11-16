import React, { useState, useEffect } from "react";
import ProductList from "../components/ProductList";
import RecommendedList from "../components/RecommendedList";
import { useAuth } from "../context/AuthContext";
import Swal from "sweetalert2";
import apiClient from "../services/api_client";

function HomePage() {
  const { token, logout, isAuthenticated, login, register } = useAuth();
  const [likedProducts, setLikedProducts] = useState([]);

  const fetchUserLikes = async () => {
    if (isAuthenticated && token) {
      try {
        const response = await apiClient.get("/likes/", {
          headers: { Authorization: `Bearer ${token}` },
        });
        const likedIds = response.data.map((like) => like.product_id);
        setLikedProducts(likedIds);
      } catch (error) {
        console.error("Error fetching user likes:", error);
      }
    }
  };

  useEffect(() => {
    fetchUserLikes();
  }, [isAuthenticated, token]);

  const handleLikeUpdate = (productId, liked) => {
    setLikedProducts((prev) => {
      if (liked) {
        if (!prev.includes(productId)) return [...prev, productId];
        return prev;
      } else {
        return prev.filter((id) => id !== productId);
      }
    });

    window.dispatchEvent(new Event("refreshRecommendations"));
  };

  const handleLoginPopup = async () => {
    await Swal.fire({
      title: "Sign In",
      html:
        '<input id="swal-username" class="swal2-input" placeholder="Username">' +
        '<input id="swal-password" type="password" class="swal2-input" placeholder="Password">',
      showCancelButton: true,
      confirmButtonText: "Login",
      cancelButtonText: "Cancel",
      preConfirm: async () => {
        const username = document.getElementById("swal-username").value;
        const password = document.getElementById("swal-password").value;
        if (!username || !password) {
          Swal.showValidationMessage("Please enter username and password");
          return false;
        }
        try {
          await login(username, password);
          Swal.fire("Welcome!", "Logged in successfully", "success");
          fetchUserLikes();
        } catch {
          Swal.showValidationMessage("Invalid credentials");
        }
      },
    });
  };


  const handleRegisterPopup = async () => {
    await Swal.fire({
      title: "Create Account",
      html:
        '<input id="swal-username" class="swal2-input" placeholder="Username">' +
        '<input id="swal-password" type="password" class="swal2-input" placeholder="Password">',
      showCancelButton: true,
      confirmButtonText: "Register",
      cancelButtonText: "Cancel",
      preConfirm: async () => {
        const username = document.getElementById("swal-username").value;
        const password = document.getElementById("swal-password").value;
        if (!username || !password) {
          Swal.showValidationMessage("Please fill all fields");
          return false;
        }
        try {
          await register(username, password);
          Swal.fire("Success", "Account created successfully!", "success");
        } catch {
          Swal.showValidationMessage("Registration failed");
        }
      },
    });
  };


  const handleLogout = () => {
    logout();
    setLikedProducts([]);
    Swal.fire({
      icon: "info",
      title: "Logged out",
      showConfirmButton: false,
      timer: 1000,
    });
  };


  const handleProtectedAction = () => {
    if (!isAuthenticated || !token) {
      Swal.fire({
        title: "Sign in required",
        text: "You need to sign in before liking products.",
        icon: "info",
        showDenyButton: true,
        confirmButtonText: "Sign In",
        denyButtonText: "Create Account",
      }).then((result) => {
        if (result.isConfirmed) handleLoginPopup();
        else if (result.isDenied) handleRegisterPopup();
      });
      return false;
    }
    return true;
  };

  return (
    <div style={{ backgroundColor: "#fafafa", minHeight: "100vh" }}>
      <header
        style={{
          position: "sticky",
          top: 0,
          zIndex: 10,
          backgroundColor: "white",
          boxShadow: "0 2px 4px rgba(0,0,0,0.1)",
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          padding: "16px 40px",
        }}
      >
        <h2 style={{ fontWeight: "700", fontSize: "22px", color: "#222" }}>
          💻 Computer Shop 🛍️
        </h2>

        {isAuthenticated && token ? (
          <div style={{ display: "flex", alignItems: "center", gap: "15px" }}>
            <span style={{ fontWeight: "500", color: "#333", fontSize: "16px" }}>
              👋 Hello, {localStorage.getItem("username")}
            </span>

            <button
              onClick={handleLogout}
              style={{
                backgroundColor: "#d90429",
                color: "white",
                border: "none",
                padding: "8px 16px",
                borderRadius: "8px",
                cursor: "pointer",
                fontWeight: "500",
              }}
            >
              Logout
            </button>
          </div>
        ) : (
          <div style={{ display: "flex", gap: "10px" }}>
            <button
              onClick={handleLoginPopup}
              style={{
                backgroundColor: "#0077b6",
                color: "white",
                border: "none",
                padding: "8px 16px",
                borderRadius: "8px",
                cursor: "pointer",
                fontWeight: "500",
              }}
            >
              Sign In
            </button>

            <button
              onClick={handleRegisterPopup}
              style={{
                backgroundColor: "#00b4d8",
                color: "white",
                border: "none",
                padding: "8px 16px",
                borderRadius: "8px",
                cursor: "pointer",
                fontWeight: "500",
              }}
            >
              Create Account
            </button>
          </div>
        )}
      </header>

      <main style={{ padding: "30px 50px" }}>
        <ProductList
          onLikeProtected={handleProtectedAction}
          likedProducts={likedProducts}
          onLikeUpdate={handleLikeUpdate}
        />

        {isAuthenticated && (
          <RecommendedList
            onLikeProtected={handleProtectedAction}
            likedProducts={likedProducts}
            onLikeUpdate={handleLikeUpdate}
          />
        )}
      </main>
    </div>
  );
}

export default HomePage;
