import React from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import Dashboard from "./components/Dashboard";
import CompanyProfile from "./components/CompanyProfile";

function App() {
  return (
    <div className="App min-h-screen bg-gray-50">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/companies/:companyId" element={<CompanyProfile />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;