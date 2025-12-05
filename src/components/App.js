// src/App.js
import React, { useState, useEffect } from 'react';
import Login from './components/Login';
import Dashboard from './components/Dashboard';
import MenuList from './components/MenuList';

function App() {
  const [token, setToken] = useState(localStorage.getItem('token') || null);

  function onLogin(t) {
    localStorage.setItem('token', t);
    setToken(t);
  }

  function logout() {
    localStorage.removeItem('token');
    setToken(null);
  }

  return (
    <div style={{padding:20}}>
      <header style={{display:'flex', justifyContent:'space-between'}}>
        <h1>Restaurant Menu Manager</h1>
        <div>
          {token ? <button onClick={logout}>Logout</button> : null}
        </div>
      </header>

      {!token ? (
        <Login onLogin={onLogin} />
      ) : (
        <>
          <Dashboard token={token} />
          <hr />
          <MenuList token={token} />
        </>
      )}
    </div>
  );
}

export default App;
