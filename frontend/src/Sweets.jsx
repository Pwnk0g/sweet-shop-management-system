import { useEffect, useState } from "react";
import { api } from "./api";

export default function Sweets() {
  const [sweets, setSweets] = useState([]);

  useEffect(() => {
    api.get("/api/sweets").then(res => setSweets(res.data));
  }, []);

  return (
    <div>
      {sweets.map(s => (
        <div key={s.id}>
          {s.name} - ${s.price}
          <button disabled={s.quantity === 0}>Purchase</button>
        </div>
      ))}
    </div>
  );
}
