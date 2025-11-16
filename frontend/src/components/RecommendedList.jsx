import React, { useEffect, useState } from "react";
import apiClient from "../services/api_client";
import ProductCard from "./ProductCard";

const RecommendedList = ({ onLikeProtected, likedProducts = [], onLikeUpdate }) => {
  const [recommended, setRecommended] = useState([]);
  const [loading, setLoading] = useState(true);

  const fetchRecommendations = async () => {
    try {
      setLoading(true);
      const res = await apiClient.get("/recommendations/");
      setRecommended(res.data.recommendations || []);
    } catch (err) {
      console.error("❌ Error fetching recommendations:", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchRecommendations();

    const refreshHandler = () => {
      fetchRecommendations();
    };
    window.addEventListener("refreshRecommendations", refreshHandler);
    return () => window.removeEventListener("refreshRecommendations", refreshHandler);
  }, []);

  if (loading) {
    return (
      <div style={{ marginTop: "40px", textAlign: "center" }}>
        <div
          style={{
            border: "4px solid #f3f3f3",
            borderTop: "4px solid #3498db",
            borderRadius: "50%",
            width: "40px",
            height: "40px",
            margin: "0 auto",
            animation: "spin 1s linear infinite",
          }}
        />
        <p style={{ marginTop: "10px", color: "#555" }}>Loading AI recommendations...</p>
        <style>
          {`
          @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
          }
        `}
        </style>
      </div>
    );
  }

  return (
    <div style={{ marginTop: "50px" }}>
      <h3 style={{ fontSize: "20px", fontWeight: "600", marginBottom: "20px" }}>
        Recommended for You ⭐
      </h3>
      <div className="product-list-grid">
        {recommended.length > 0 ? (
          recommended.map((p) => (
            <ProductCard
              key={p.id}
              product={p}
              likedProducts={likedProducts}
              onLikeProtected={onLikeProtected}
              onLikeUpdate={onLikeUpdate}
            />
          ))
        ) : (
          <p>No recommendations yet.</p>
        )}
      </div>
    </div>
  );
};

export default RecommendedList;
