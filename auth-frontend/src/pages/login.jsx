import { useState } from "react";
import { loginUser } from "../api/auth";
import { Link, useNavigate } from "react-router-dom";
import "./auth.css";

export default function Login() {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    email: "",
    password: "",
  });

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const res = await loginUser(form);
      const token = res?.data?.access_token;

      if (token) {
        localStorage.setItem("token", token);

        // CLEAR FORM STATE
        setForm({ email: "", password: "" });

        // RESET FORM DOM
        e.target.reset();

        navigate("/dashboard", { replace: true });
      }
    } catch (err) {
      alert("Login failed");
    }
  };

  return (
    <div className="auth-bg">
      <form
        className="auth-card"
        onSubmit={handleSubmit}
        autoComplete="off"
      >
        <h2 className="auth-title">Login</h2>

        <input
          type="email"
          name="new-email"
          autoComplete="off"
          placeholder="Email"
          value={form.email}
          onChange={(e) =>
            setForm({ ...form, email: e.target.value })
          }
        />

        <input
          type="password"
          name="new-password"
          autoComplete="new-password"
          placeholder="Password"
          value={form.password}
          onChange={(e) =>
            setForm({ ...form, password: e.target.value })
          }
        />

        <button type="submit" className="auth-btn">
          Login
        </button>

        <Link className="auth-link" to="/register">
          Create account
        </Link>
      </form>
    </div>
  );
}