import React, { useEffect, useState } from "react";
import apiClient from "../services/api_client";
import ProductCard from "./ProductCard";
import "../styles/products.css";

const ProductList = ({ likedProducts = [], onLikeProtected, onLikeUpdate }) => {
  const [products, setProducts] = useState([]);

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const res = await apiClient.get("/products/");
        setProducts(res.data || []);
      } catch (err) {
        console.error("Error fetching products:", err);
      }
    };
    fetchProducts();
  }, []);

  return (
    <div className="product-list-grid">
      {products.map((p) => (
        <ProductCard
          key={p.id}
          product={p}
          likedProducts={likedProducts}
          onLikeProtected={onLikeProtected}
          onLikeUpdate={onLikeUpdate}
        />
      ))}
    </div>
  );
};

export default ProductList;
