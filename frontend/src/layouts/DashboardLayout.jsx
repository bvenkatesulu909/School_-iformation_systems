import React from 'react';
import { Outlet } from 'react-router-dom';

const DashboardLayout = ({ children }) => {
  return (
    <div className="min-h-screen bg-gray-50 flex">
      {/* Sidebar */}
      <aside className="w-64 bg-white border-r border-gray-200">
        <div className="p-6">
          <div className="flex items-center space-x-3">
            <div className="h-8 w-8 bg-indigo-600 rounded flex items-center justify-center">
              <span className="text-white text-xs font-bold">SIS</span>
            </div>
            <div className="space-y-1">
              <p className="text-sm font-medium text-gray-900">School Info System</p>
              <p className="text-xs text-gray-500">Dashboard</p>
            </div>
          </div>
          <nav className="mt-10 space-y-2">
            <a href="#" className="flex items-center px-3 py-2 text-sm font-medium text-gray-700 hover:bg-gray-100 rounded-md">
              Dashboard
            </a>
            <a href="#" className="flex items-center px-3 py-2 text-sm font-medium text-gray-500 hover:bg-gray-100 hover:text-gray-900 rounded-md">
              Students
            </a>
            <a href="#" className="flex items-center px-3 py-2 text-sm font-medium text-gray-500 hover:bg-gray-100 hover:text-gray-900 rounded-md">
              Attendance
            </a>
            <a href="#" className="flex items-center px-3 py-2 text-sm font-medium text-gray-500 hover:bg-gray-100 hover:text-gray-900 rounded-md">
              Fees
            </a>
            <a href="#" className="flex items-center px-3 py-2 text-sm font-medium text-gray-500 hover:bg-gray-100 hover:text-gray-900 rounded-md">
              Academics
            </a>
            <a href="#" className="flex items-center px-3 py-2 text-sm font-medium text-gray-500 hover:bg-gray-100 hover:text-gray-900 rounded-md">
              Schedule
            </a>
            <a href="#" className="flex items-center px-3 py-2 text-sm font-medium text-gray-500 hover:bg-gray-100 hover:text-gray-900 rounded-md">
              Reports
            </a>
          </nav>
        </div>
      </aside>

      {/* Main Content */}
      <div className="flex-1 p-6">
        <header className="mb-6">
          <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
          <p className="mt-1 text-gray-600">Overview of school operations</p>
        </header>
        <Outlet />
      </div>
    </div>
  );
};

export default DashboardLayout;