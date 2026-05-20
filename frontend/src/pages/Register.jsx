import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { toast } from 'react-toastify';
import { authAPI } from '../services/api';
import './Login.css';

const ROLES = [
  { value: 'admin',     label: 'Admin' },
  { value: 'manager',   label: 'Manager' },
  { value: 'developer', label: 'Developer' },
  { value: 'viewer',    label: 'Viewer' },
];

export default function Register() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    username: '', email: '', first_name: '', last_name: '',
    role: 'developer', password: '', password2: '',
  });
  const [loading, setLoading] = useState(false);

  const handleChange = e =>
    setForm(f => ({ ...f, [e.target.name]: e.target.value }));

  const handleSubmit = async e => {
    e.preventDefault();
    if (form.password !== form.password2) {
      toast.error('Passwords do not match');
      return;
    }
    if (form.password.length < 8) {
      toast.error('Password must be at least 8 characters');
      return;
    }
    setLoading(true);
    try {
      await authAPI.register(form);
      toast.success('Account created! Please log in.');
      navigate('/login');
    } catch (err) {
      const data = err.response?.data;
      if (data && typeof data === 'object') {
        const first = Object.entries(data)[0];
        if (first) {
          const msg = Array.isArray(first[1]) ? first[1][0] : first[1];
          toast.error(`${first[0]}: ${msg}`);
          return;
        }
      }
      toast.error('Registration failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-card" style={{ maxWidth: 480 }}>
        <div className="auth-logo">⚡</div>
        <h1 className="auth-title">Create account</h1>
        <p className="auth-subtitle">Fill in your details below</p>

        <form className="auth-form" onSubmit={handleSubmit}>
          <div className="form-row">
            <div className="form-group">
              <label htmlFor="first_name">First name</label>
              <input
                id="first_name" name="first_name" type="text"
                placeholder="John" value={form.first_name}
                onChange={handleChange}
              />
            </div>
            <div className="form-group">
              <label htmlFor="last_name">Last name</label>
              <input
                id="last_name" name="last_name" type="text"
                placeholder="Doe" value={form.last_name}
                onChange={handleChange}
              />
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="username">Username <span style={{color:'#f38ba8'}}>*</span></label>
            <input
              id="username" name="username" type="text"
              autoComplete="username" placeholder="johndoe"
              value={form.username} onChange={handleChange} required
            />
          </div>

          <div className="form-group">
            <label htmlFor="email">Email</label>
            <input
              id="email" name="email" type="email"
              autoComplete="email" placeholder="john@example.com"
              value={form.email} onChange={handleChange}
            />
          </div>

          <div className="form-group">
            <label htmlFor="role">Role</label>
            <select id="role" name="role" value={form.role} onChange={handleChange}>
              {ROLES.map(r => (
                <option key={r.value} value={r.value}>{r.label}</option>
              ))}
            </select>
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="password">Password <span style={{color:'#f38ba8'}}>*</span></label>
              <input
                id="password" name="password" type="password"
                autoComplete="new-password" placeholder="Min 8 chars"
                value={form.password} onChange={handleChange} required
              />
            </div>
            <div className="form-group">
              <label htmlFor="password2">Confirm password <span style={{color:'#f38ba8'}}>*</span></label>
              <input
                id="password2" name="password2" type="password"
                autoComplete="new-password" placeholder="Repeat password"
                value={form.password2} onChange={handleChange} required
              />
            </div>
          </div>

          <button className="auth-btn" type="submit" disabled={loading}>
            {loading ? <span className="auth-spinner" /> : 'Create Account'}
          </button>
        </form>

        <p className="auth-switch">
          Already have an account? <Link to="/login">Sign in</Link>
        </p>
      </div>
    </div>
  );
}
