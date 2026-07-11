import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const DashboardPage = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  return (
    <div className="p-6">
      <div className="max-w-7xl mx-auto">
        <div className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-2xl font-bold text-gray-900">
              Welcome, {user?.name || 'User'}
            </h1>
            <p className="text-gray-600 mt-1">
              School Information System Dashboard
            </p>
          </div>
          <button
            onClick={() => { logout(); navigate('/login'); }}
            className="px-4 py-2 bg-red-600 text-white rounded-md hover:bg-red-700"
          >
            Logout
          </button>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-sm text-gray-600">Total Students</div>
            <div className="text-3xl font-bold text-indigo-600">0</div>
          </div>
          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-sm text-gray-600">Total Staff</div>
            <div className="text-3xl font-bold text-green-600">0</div>
          </div>
          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-sm text-gray-600">Attendance Today</div>
            <div className="text-3xl font-bold text-blue-600">--</div>
          </div>
          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-sm text-gray-600">Pending Fees</div>
            <div className="text-3xl font-bold text-yellow-600">₹0</div>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-lg font-semibold text-gray-900 mb-4">Quick Actions</h2>
            <div className="space-y-3">
              <button className="w-full text-left px-4 py-3 bg-indigo-50 text-indigo-700 rounded-md hover:bg-indigo-100">
                Mark Student Attendance
              </button>
              <button className="w-full text-left px-4 py-3 bg-green-50 text-green-700 rounded-md hover:bg-green-100">
                Record Fee Payment
              </button>
              <button className="w-full text-left px-4 py-3 bg-blue-50 text-blue-700 rounded-md hover:bg-blue-100">
                Enter Exam Marks
              </button>
              <button className="w-full text-left px-4 py-3 bg-purple-50 text-purple-700 rounded-md hover:bg-purple-100">
                View Daily Report
              </button>
            </div>
          </div>
          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-lg font-semibold text-gray-900 mb-4">Recent Activity</h2>
            <p className="text-gray-500 text-sm">No recent activity. Start using the system to see updates.</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default DashboardPage;