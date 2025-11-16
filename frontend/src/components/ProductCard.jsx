import React, { useState } from "react";
import apiClient from "../services/api_client";

const ProductCard = ({ product, onLikeProtected, likedProducts = [], onLikeUpdate }) => {
  const [cooldown, setCooldown] = useState(false);

  const isLiked = likedProducts.includes(product.id);

  const handleLike = async () => {
    if (cooldown) return;
    if (onLikeProtected && !onLikeProtected()) return;

    const token = localStorage.getItem("token");
    const newLiked = !isLiked;

    if (onLikeUpdate) onLikeUpdate(product.id, newLiked);

    try {
      await apiClient.post(
        "/likes/",
        { product_id: product.id },
        {
          headers: {
            Authorization: token ? `Bearer ${token}` : "",
            "Content-Type": "application/json",
          },
        }
      );
    } catch (err) {
      console.error("Error liking product:", err.response?.data || err.message);
    }

    setCooldown(true);
    setTimeout(() => {
      window.dispatchEvent(new Event("refreshRecommendations"));
      setCooldown(false);
    }, 2500);
  };

  const colors = [
    "#FFCDD2", "#F8BBD0", "#E1BEE7", "#D1C4E9", "#C5CAE9",
    "#BBDEFB", "#B3E5FC", "#B2EBF2", "#B2DFDB", "#C8E6C9",
    "#DCEDC8", "#F0F4C3", "#FFF9C4", "#FFECB3", "#FFE0B2",
    "#FFCCBC", "#D7CCC8", "#F5F5F5", "#CFD8DC",
  ];
  const bgColor = colors[product.id % colors.length];

  return (
    <div
      style={{
        backgroundColor: bgColor,
        borderRadius: "12px",
        boxShadow: "0 6px 16px rgba(0,0,0,0.08)",
        padding: "18px",
        transition: "transform 0.2s ease, box-shadow 0.2s ease",
      }}
      onMouseEnter={(e) => (e.currentTarget.style.transform = "translateY(-4px)")}
      onMouseLeave={(e) => (e.currentTarget.style.transform = "translateY(0)")}
    >
      <h3 style={{ fontSize: "18px", fontWeight: "600", marginBottom: "6px", color: "#222" }}>
        {product.title}
      </h3>

      <p style={{ fontSize: "14px", color: "#333", minHeight: "40px", marginBottom: "10px" }}>
        {product.description}
      </p>

      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <strong style={{ fontSize: "15px", color: "#000" }}>${product.price}</strong>

        <button
          onClick={handleLike}
          disabled={cooldown}
          style={{
            background: isLiked ? "#ffb6b9" : "#fff",
            border: "1px solid #ddd",
            borderRadius: "6px",
            cursor: cooldown ? "not-allowed" : "pointer",
            padding: "6px 10px",
            boxShadow: isLiked ? "0 2px 6px rgba(255,0,0,0.2)" : "none",
            transition: "all 0.15s ease",
          }}
        >
          {isLiked ? "❤️ Liked" : "🤍 Like"}
        </button>
      </div>
    </div>
  );
};

export default ProductCard;
