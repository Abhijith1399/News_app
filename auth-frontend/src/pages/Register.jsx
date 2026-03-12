import { useState } from "react";
import { registerUser } from "../api/auth";
import { Link, useNavigate } from "react-router-dom";
import "./auth.css";

export default function Register() {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    username: "",
    email: "",
    password: "",
  });

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      await registerUser(form);

      // CLEAR STATE
      setForm({
        username: "",
        email: "",
        password: "",
      });

      // RESET FORM DOM
      e.target.reset();

      navigate("/", { replace: true });
    } catch (err) {
      alert("Registration failed");
    }
  };

  return (
    <div className="auth-bg">
      <form
        className="auth-card"
        onSubmit={handleSubmit}
        autoComplete="off"
      >
        <h2 className="auth-title">Register</h2>

        <input
          type="text"
          name="new-username"
          autoComplete="off"
          placeholder="Username"
          value={form.username}
          onChange={(e) =>
            setForm({ ...form, username: e.target.value })
          }
        />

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
          Register
        </button>

        <Link className="auth-link" to="/">
          Already have an account?
        </Link>
      </form>
    </div>
  );
}