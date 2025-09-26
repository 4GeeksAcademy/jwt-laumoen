import { useEffect, useState } from "react";
import axios from "axios";

export default function Private() {
  const [message, setMessage] = useState("");

  useEffect(() => {
    const token = sessionStorage.getItem("token");
    if (!token) {
      setMessage("No estás autenticado");
      return;
    }
    axios.get("http://localhost:5000/private", { headers: { Authorization: `Bearer ${token}` } })
      .then(res => setMessage(res.data.message))
      .catch(err => setMessage("Token inválido"));
  }, []);

  return <h1>{message}</h1>;
}