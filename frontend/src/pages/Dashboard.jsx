import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { authAPI, userAPI } from '../services/api';
import { toast } from 'react-toastify';
import './Dashboard.css';

export default function Dashboard() {
  const { user, hasRole } = useAuth();
  const [health, setHealth]   = useState(null);
  const [users, setUsers]     = useState([]);
  const [loadingUsers, setLoadingUsers] = useState(false);

  // Health check on mount
  useEffect(() => {
    import('../services/api').then(({ default: api }) =>
      api.get('/health/').then(r => setHealth(r.data)).catch(() => setHealth({ status: 'error' }))
    );
  }, []);

  // Load users list (admin only)
  useEffect(() => {
    if (!hasRole('admin', 'manager')) return;
    setLoadingUsers(true);
    userAPI.getAll()
      .then(r => setUsers(r.data?.results ?? r.data))
      .catch(() => toast.error('Failed to load users'))
      .finally(() => setLoadingUsers(false));
  }, []);

  const displayName = user?.first_name
    ? `${user.first_name} ${user.last_name || ''}`.trim()
    : user?.username;

  return (
    <div className="dashboard">
      {/* Header */}
      <div className="dash-header">
        <div>
          <h1 className="dash-title">Dashboard</h1>
          <p className="dash-sub">Welcome back, {displayName}!</p>
        </div>
        <div className={`health-badge ${health?.status === 'ok' ? 'health-ok' : health ? 'health-err' : 'health-loading'}`}>
          {health ? (health.status === 'ok' ? '● API Online' : '● API Error') : '○ Checking...'}
        </div>
      </div>

      {/* Stat cards */}
      <div className="dash-cards">
        <StatCard icon="👤" label="Logged in as" value={displayName} sub={user?.role} />
        <StatCard icon="🔑" label="Email" value={user?.email || '—'} />
        <StatCard icon="🛡️" label="Role" value={user?.role || '—'} sub={`ID: ${user?.id}`} />
        <StatCard
          icon="🌐"
          label="API Status"
          value={health?.status === 'ok' ? 'Healthy' : health ? 'Error' : 'Checking…'}
          sub={health?.django_version ? `Django ${health.django_version} · ${health.total_users} users` : ''}
        />
      </div>

      {/* Users table — admin/manager only */}
      {hasRole('admin', 'manager') && (
        <div className="dash-section">
          <h2 className="section-title">All Users</h2>
          {loadingUsers ? (
            <div className="loading-row">Loading…</div>
          ) : (
            <div className="users-table-wrap">
              <table className="users-table">
                <thead>
                  <tr>
                    <th>#</th>
                    <th>Username</th>
                    <th>Name</th>
                    <th>Email</th>
                    <th>Role</th>
                    <th>Active</th>
                  </tr>
                </thead>
                <tbody>
                  {users.map((u, i) => (
                    <tr key={u.id}>
                      <td>{i + 1}</td>
                      <td><strong>{u.username}</strong></td>
                      <td>{u.first_name ? `${u.first_name} ${u.last_name || ''}`.trim() : '—'}</td>
                      <td>{u.email || '—'}</td>
                      <td><span className={`role-chip role-${u.role}`}>{u.role}</span></td>
                      <td>{u.is_active ? '✅' : '❌'}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              {users.length === 0 && <div className="empty-row">No users found.</div>}
            </div>
          )}
        </div>
      )}

      {/* Profile section */}
      <div className="dash-section">
        <h2 className="section-title">Your Profile</h2>
        <div className="profile-grid">
          {[
            ['Username',   user?.username],
            ['First name', user?.first_name || '—'],
            ['Last name',  user?.last_name  || '—'],
            ['Email',      user?.email      || '—'],
            ['Role',       user?.role       || '—'],
            ['Phone',      user?.phone      || '—'],
            ['Joined',     user?.date_joined ? new Date(user.date_joined).toLocaleDateString() : '—'],
          ].map(([k, v]) => (
            <div key={k} className="profile-item">
              <div className="profile-key">{k}</div>
              <div className="profile-val">{v}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

function StatCard({ icon, label, value, sub }) {
  return (
    <div className="stat-card">
      <div className="stat-icon">{icon}</div>
      <div className="stat-body">
        <div className="stat-label">{label}</div>
        <div className="stat-value">{value}</div>
        {sub && <div className="stat-sub">{sub}</div>}
      </div>
    </div>
  );
}
